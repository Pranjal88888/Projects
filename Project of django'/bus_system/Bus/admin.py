from django.contrib import admin

from Bus.models import Bus, DailyAssignment, Route, RouteStop, Staff


class RouteStopInline(admin.TabularInline):
    model = RouteStop
    extra = 1
    fields = ('stop_number', 'stop_name')
    ordering = ('stop_number',)


class DriverOnBusInline(admin.TabularInline):
    model = DailyAssignment
    extra = 0
    fields = ('date', 'driver', 'conductor', 'cleaner')
    ordering = ('-date',)
    autocomplete_fields = ('driver', 'conductor', 'cleaner')
    verbose_name = 'Staff on this bus'
    verbose_name_plural = 'Staff on this bus'


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_point', 'end_point', 'stop_count')
    list_display_links = ('name',)
    search_fields = ('name', 'start_point', 'end_point', 'stops__stop_name')
    inlines = (RouteStopInline,)

    @admin.display(description='Stops')
    def stop_count(self, obj):
        return obj.stops.count()


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = (
        'date', 'bus_no', 'route', 'depo', 'pickup_location',
        'departure_time', 'arrival_time', 'destination_reaching_time', 'current_driver',
    )
    list_display_links = ('bus_no',)
    list_filter = ('date', 'depo', 'route')
    search_fields = (
        'bus_no',
        'chassis_no',
        'model',
        'depo',
        'route__name',
        'route__start_point',
        'route__end_point',
        'route__stops__stop_name',
    )
    date_hierarchy = 'date'
    ordering = ('-date', 'bus_no')
    autocomplete_fields = ('route',)
    inlines = (DriverOnBusInline,)

    @admin.display(description='Latest driver')
    def current_driver(self, obj):
        assignment = obj.assignments.order_by('-date').first()
        return assignment.driver if assignment and assignment.driver else '—'


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'phone', 'license_no')
    list_display_links = ('name',)
    list_filter = ('role',)
    search_fields = ('name', 'phone', 'license_no')
    ordering = ('role', 'name')


@admin.register(DailyAssignment)
class DailyAssignmentAdmin(admin.ModelAdmin):
    list_display = ('date', 'bus', 'bus_no', 'driver', 'conductor', 'cleaner')
    list_display_links = ('date', 'bus')
    list_filter = ('date', 'bus__depo', 'bus', 'bus__route', 'driver', 'conductor', 'cleaner')
    search_fields = (
        'driver__name',
        'conductor__name',
        'cleaner__name',
        '=bus__bus_no',
        'bus__chassis_no',
        'bus__route__name',
        'bus__route__stops__stop_name',
        'bus__depo',
    )
    date_hierarchy = 'date'
    ordering = ('-date', 'bus__bus_no')
    autocomplete_fields = ('bus', 'driver', 'conductor', 'cleaner')

    @admin.display(description='Bus no', ordering='bus__bus_no')
    def bus_no(self, obj):
        return obj.bus.bus_no
