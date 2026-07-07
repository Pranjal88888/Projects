from datetime import date, datetime, timedelta

from django.db.models import Prefetch
from django.shortcuts import render
from django.utils import timezone

from Bus.models import Bus, DailyAssignment, Route, RouteStop


def _format_time(value):
    if not value:
        return '—'
    return value.strftime('%I:%M %p')


def _route_ids_between(from_place, to_place):
    from_place = from_place.strip().lower()
    to_place = to_place.strip().lower()
    matching_ids = []

    routes = Route.objects.prefetch_related(
        Prefetch('stops', queryset=RouteStop.objects.order_by('stop_number'))
    )

    for route in routes:
        stops = list(route.stops.all())
        if not stops:
            continue

        if from_place and to_place:
            from_idx = next(
                (i for i, stop in enumerate(stops) if from_place in stop.stop_name.lower()),
                None,
            )
            to_idx = next(
                (i for i, stop in enumerate(stops) if to_place in stop.stop_name.lower()),
                None,
            )
            if from_idx is not None and to_idx is not None and from_idx < to_idx:
                matching_ids.append(route.id)
        elif from_place:
            if any(from_place in stop.stop_name.lower() for stop in stops):
                matching_ids.append(route.id)
        elif to_place:
            if any(to_place in stop.stop_name.lower() for stop in stops):
                matching_ids.append(route.id)

    return matching_ids


def _route_ids_for_city(city):
    city = city.strip().lower()
    matching_ids = []

    routes = Route.objects.prefetch_related(
        Prefetch('stops', queryset=RouteStop.objects.order_by('stop_number'))
    )

    for route in routes:
        # Timetable city search means buses starting/running from that city.
        # Do not include routes where city appears only as destination.
        if city in route.start_point.lower():
            matching_ids.append(route.id)
            continue

        if any(city in stop.stop_name.lower() for stop in route.stops.all()[:2]):
            matching_ids.append(route.id)

    return matching_ids


def _build_stop_schedule(bus, stops):
    if not stops:
        return []

    if not bus.departure_time:
        return [
            {
                'stop_number': stop.stop_number,
                'stop_name': stop.stop_name,
                'arrival_time': '—',
            }
            for stop in stops
        ]

    end_time = bus.destination_reaching_time or bus.arrival_time
    if not end_time:
        return [
            {
                'stop_number': stop.stop_number,
                'stop_name': stop.stop_name,
                'arrival_time': _format_time(bus.departure_time) if index == 0 else '—',
            }
            for index, stop in enumerate(stops)
        ]

    start = datetime.combine(date.today(), bus.departure_time)
    end = datetime.combine(date.today(), end_time)
    if end < start:
        end += timedelta(days=1)

    total_stops = len(stops)
    gap = (end - start) / (total_stops - 1) if total_stops > 1 else timedelta(0)

    schedule = []
    for index, stop in enumerate(stops):
        stop_time = start + (gap * index)
        schedule.append({
            'stop_number': stop.stop_number,
            'stop_name': stop.stop_name,
            'arrival_time': stop_time.strftime('%I:%M %p'),
        })
    return schedule


def _build_timetable_result(bus):
    route = bus.route
    stops = list(route.stops.all()) if route else []

    return {
        'bus': bus,
        'bus_no': bus.bus_no,
        'route_name': route.name if route else '—',
        'start_point': route.start_point if route else '—',
        'end_point': route.end_point if route else '—',
        'departure_time': _format_time(bus.departure_time),
        'arrival_time': _format_time(bus.arrival_time),
        'stop_schedule': _build_stop_schedule(bus, stops),
    }


def _resolve_stop_name(stops, place):
    place = place.strip().lower()
    if not place:
        return ''
    for stop in stops:
        if place in stop.stop_name.lower():
            return stop.stop_name
    return place.title()


def _build_bus_result(bus, from_place, to_place):
    stops = list(bus.route.stops.all()) if bus.route else []
    route_stops = ' → '.join(stop.stop_name for stop in stops)

    from_name = _resolve_stop_name(stops, from_place) if from_place else (
        bus.route.start_point if bus.route else '—'
    )
    to_name = _resolve_stop_name(stops, to_place) if to_place else (
        bus.route.end_point if bus.route else '—'
    )

    return {
        'bus': bus,
        'from_name': from_name or '—',
        'to_name': to_name or '—',
        'route_stops': route_stops or '—',
        'departure_time': _format_time(bus.departure_time),
        'arrival_time': _format_time(bus.arrival_time),
        'pickup_location': bus.pickup_point,
        'destination_reaching_time': _format_time(bus.destination_reaching_time or bus.arrival_time),
    }


def home_search(request):
    from_place = request.GET.get('from_place', '').strip()
    to_place = request.GET.get('to_place', '').strip()
    date = request.GET.get('date', '').strip()
    searched = 'search' in request.GET

    results = []
    result_count = 0

    if searched:
        buses = Bus.objects.select_related('route').prefetch_related(
            Prefetch('route__stops', queryset=RouteStop.objects.order_by('stop_number'))
        )

        if date:
            buses = buses.filter(date=date)

        if from_place or to_place:
            route_ids = _route_ids_between(from_place, to_place)
            buses = buses.filter(route_id__in=route_ids)

        buses = buses.order_by('bus_no')
        results = [_build_bus_result(bus, from_place, to_place) for bus in buses]
        result_count = len(results)

    context = {
        'from_place': from_place,
        'to_place': to_place,
        'date': date,
        'searched': searched,
        'results': results,
        'result_count': result_count,
    }
    return render(request, 'Bus/home.html', context)


def assignment_list(request):
    selected_date = request.GET.get('date', '').strip()
    bus_no = request.GET.get('bus_no', '').strip()
    searched = 'search' in request.GET

    assignments = DailyAssignment.objects.select_related(
        'bus', 'driver', 'conductor', 'cleaner'
    )

    if searched:
        if selected_date:
            assignments = assignments.filter(date=selected_date)
        else:
            today = timezone.localdate()
            assignments = assignments.filter(date__lte=today)

        if bus_no:
            assignments = assignments.filter(bus__bus_no=bus_no)

    assignments = assignments.order_by('-date', 'bus__bus_no')

    context = {
        'selected_date': selected_date,
        'bus_no': bus_no,
        'searched': searched,
        'assignment_count': assignments.count() if searched else 0,
        'assignments': assignments if searched else [],
    }
    return render(request, 'Bus/assignments.html', context)


def timetable_search(request):
    city = request.GET.get('city', '').strip()
    searched = 'search' in request.GET

    results = []
    result_count = 0

    if searched and city:
        route_ids = _route_ids_for_city(city)
        buses = Bus.objects.select_related('route').prefetch_related(
            Prefetch('route__stops', queryset=RouteStop.objects.order_by('stop_number'))
        ).filter(route_id__in=route_ids).order_by('bus_no', '-date')

        seen_bus_nos = set()
        unique_buses = []
        for bus in buses:
            if bus.bus_no not in seen_bus_nos:
                seen_bus_nos.add(bus.bus_no)
                unique_buses.append(bus)

        results = [_build_timetable_result(bus) for bus in unique_buses]
        result_count = len(results)

    context = {
        'city': city,
        'searched': searched,
        'results': results,
        'result_count': result_count,
    }
    return render(request, 'Bus/timetable.html', context)
