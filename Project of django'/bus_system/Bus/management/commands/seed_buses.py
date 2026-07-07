from datetime import date, time, timedelta
import random

from django.core.management.base import BaseCommand
from django.db import connection

from Bus.models import Bus, DailyAssignment, Route, RouteStop, Staff


def bus_has_time_fields():
    with connection.cursor() as cursor:
        columns = [
            col.name
            for col in connection.introspection.get_table_description(cursor, 'Bus_bus')
        ]
    return 'departure_time' in columns


ROUTES = [
    {
        'name': 'Sector 30 to Adalaj',
        'start_point': 'Sector 30',
        'end_point': 'Adalaj',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Gandhinagar Depot',
            'Sector 30',
            'Sector 21',
            'Koba Circle',
            'Adalaj',
        ],
        'services': [
            {'bus_no': 19, 'model': 'Ashok Leyland Viking', 'dep': '06:30', 'arr': '08:15', 'dest': '08:00'},
            {'bus_no': 27, 'model': 'Tata Marcopolo', 'dep': '09:00', 'arr': '10:30', 'dest': '10:15'},
            {'bus_no': 41, 'model': 'Ashok Leyland JanBus', 'dep': '17:30', 'arr': '19:00', 'dest': '18:45'},
        ],
    },
    {
        'name': 'Sector 16 to Koba Circle',
        'start_point': 'Sector 16',
        'end_point': 'Koba Circle',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Gandhinagar Depot',
            'Sector 16',
            'Sector 11',
            'Infocity',
            'Koba Circle',
        ],
        'services': [
            {'bus_no': 12, 'model': 'Ashok Leyland Viking', 'dep': '07:00', 'arr': '08:00', 'dest': '07:50'},
            {'bus_no': 33, 'model': 'Tata Starbus', 'dep': '12:30', 'arr': '13:30', 'dest': '13:20'},
            {'bus_no': 58, 'model': 'Ashok Leyland JanBus', 'dep': '18:00', 'arr': '19:00', 'dest': '18:50'},
        ],
    },
    {
        'name': 'Sector 21 to Ahmedabad Kalupur',
        'start_point': 'Sector 21',
        'end_point': 'Ahmedabad Kalupur',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Gandhinagar Depot',
            'Sector 21',
            'Chiloda',
            'Ranip',
            'Sabarmati',
            'Ahmedabad Kalupur',
        ],
        'services': [
            {'bus_no': 8, 'model': 'Ashok Leyland Viking', 'dep': '06:00', 'arr': '08:30', 'dest': '08:15'},
            {'bus_no': 22, 'model': 'Tata Marcopolo', 'dep': '10:00', 'arr': '12:30', 'dest': '12:15'},
            {'bus_no': 45, 'model': 'Ashok Leyland JanBus', 'dep': '16:00', 'arr': '18:30', 'dest': '18:15'},
        ],
    },
    {
        'name': 'Gandhinagar to Infocity',
        'start_point': 'Gandhinagar Bus Stand',
        'end_point': 'Infocity',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Gandhinagar Bus Stand',
            'Sector 7',
            'Sector 14',
            'Sector 16',
            'Infocity',
        ],
        'services': [
            {'bus_no': 5, 'model': 'Tata Starbus', 'dep': '07:15', 'arr': '08:00', 'dest': '07:55'},
            {'bus_no': 14, 'model': 'Ashok Leyland Viking', 'dep': '13:00', 'arr': '13:45', 'dest': '13:40'},
            {'bus_no': 36, 'model': 'Tata Marcopolo', 'dep': '19:15', 'arr': '20:00', 'dest': '19:55'},
        ],
    },
    {
        'name': 'Ahmedabad to Vadodara',
        'start_point': 'Ahmedabad',
        'end_point': 'Vadodara',
        'depo': 'Ahmedabad Depot',
        'stops': [
            'Ahmedabad Depot',
            'Naroda',
            'Nadiad',
            'Anand',
            'Vadodara',
        ],
        'services': [
            {'bus_no': 101, 'model': 'Volvo Multi-Axle', 'dep': '05:30', 'arr': '09:00', 'dest': '08:45'},
            {'bus_no': 118, 'model': 'Ashok Leyland JanBus', 'dep': '11:00', 'arr': '14:30', 'dest': '14:15'},
            {'bus_no': 142, 'model': 'Volvo Multi-Axle', 'dep': '18:00', 'arr': '21:30', 'dest': '21:15'},
        ],
    },
    {
        'name': 'Ahmedabad to Surat',
        'start_point': 'Ahmedabad',
        'end_point': 'Surat',
        'depo': 'Ahmedabad Depot',
        'stops': [
            'Ahmedabad Depot',
            'Nadiad',
            'Bharuch',
            'Kamrej',
            'Surat',
        ],
        'services': [
            {'bus_no': 201, 'model': 'Volvo Multi-Axle', 'dep': '06:00', 'arr': '11:00', 'dest': '10:45'},
            {'bus_no': 215, 'model': 'Ashok Leyland JanBus', 'dep': '14:00', 'arr': '19:00', 'dest': '18:45'},
        ],
    },
    {
        'name': 'Sector 30 to Chandkheda',
        'start_point': 'Sector 30',
        'end_point': 'Chandkheda',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Gandhinagar Depot',
            'Sector 30',
            'Sector 4',
            'Motera',
            'Chandkheda',
        ],
        'services': [
            {'bus_no': 51, 'model': 'Tata Starbus', 'dep': '08:00', 'arr': '09:30', 'dest': '09:15'},
            {'bus_no': 62, 'model': 'Ashok Leyland Viking', 'dep': '15:30', 'arr': '17:00', 'dest': '16:45'},
        ],
    },
    {
        'name': 'Koba Circle to Mahudi',
        'start_point': 'Koba Circle',
        'end_point': 'Mahudi',
        'depo': 'Gandhinagar Depot',
        'stops': [
            'Koba Circle',
            'Pethapur',
            'Visnagar Road',
            'Mahudi',
        ],
        'services': [
            {'bus_no': 73, 'model': 'Ashok Leyland JanBus', 'dep': '06:45', 'arr': '08:30', 'dest': '08:15'},
            {'bus_no': 88, 'model': 'Tata Marcopolo', 'dep': '16:45', 'arr': '18:30', 'dest': '18:15'},
        ],
    },
    {
        'name': 'Mumbai to Pune',
        'start_point': 'Mumbai',
        'end_point': 'Pune',
        'depo': 'Mumbai Central Depot',
        'stops': ['Mumbai Central', 'Chembur', 'Panvel', 'Lonavala', 'Pune Station'],
        'services': [
            {'bus_no': 301, 'model': 'Volvo Multi-Axle', 'dep': '06:15', 'arr': '10:00', 'dest': '09:45'},
            {'bus_no': 312, 'model': 'Scania Intercity', 'dep': '15:00', 'arr': '18:45', 'dest': '18:30'},
        ],
    },
    {
        'name': 'Delhi to Jaipur',
        'start_point': 'Delhi',
        'end_point': 'Jaipur',
        'depo': 'Kashmere Gate Depot',
        'stops': ['Delhi ISBT', 'Gurugram', 'Neemrana', 'Kotputli', 'Jaipur Sindhi Camp'],
        'services': [
            {'bus_no': 325, 'model': 'Ashok Leyland JanBus', 'dep': '07:00', 'arr': '12:30', 'dest': '12:15'},
            {'bus_no': 338, 'model': 'Tata Marcopolo', 'dep': '20:00', 'arr': '01:30', 'dest': '01:15'},
        ],
    },
    {
        'name': 'Jaipur City Center to Amer Fort',
        'start_point': 'Jaipur',
        'end_point': 'Amer Fort',
        'depo': 'Jaipur Sindhi Camp Depot',
        'stops': ['Jaipur Sindhi Camp', 'MI Road', 'Badi Chaupar', 'Jal Mahal', 'Amer Fort'],
        'services': [
            {'bus_no': 526, 'model': 'Tata Starbus', 'dep': '06:30', 'arr': '08:00', 'dest': '07:50'},
            {'bus_no': 539, 'model': 'Ashok Leyland Viking', 'dep': '16:00', 'arr': '17:30', 'dest': '17:20'},
        ],
    },
    {
        'name': 'Jaipur Railway Station to Mansarovar',
        'start_point': 'Jaipur',
        'end_point': 'Mansarovar',
        'depo': 'Jaipur Sindhi Camp Depot',
        'stops': ['Jaipur Railway Station', 'Ajmer Road', 'Sodala', 'Gopalpura', 'Mansarovar'],
        'services': [
            {'bus_no': 548, 'model': 'Tata Marcopolo', 'dep': '07:15', 'arr': '08:45', 'dest': '08:35'},
            {'bus_no': 557, 'model': 'Ashok Leyland JanBus', 'dep': '18:00', 'arr': '19:30', 'dest': '19:20'},
        ],
    },
    {
        'name': 'Bengaluru to Mysuru',
        'start_point': 'Bengaluru',
        'end_point': 'Mysuru',
        'depo': 'Kempegowda Bus Station',
        'stops': ['Majestic', 'Ramanagara', 'Mandya', 'Srirangapatna', 'Mysuru'],
        'services': [
            {'bus_no': 351, 'model': 'Tata Starbus', 'dep': '05:45', 'arr': '09:30', 'dest': '09:15'},
            {'bus_no': 363, 'model': 'Ashok Leyland Viking', 'dep': '17:15', 'arr': '21:00', 'dest': '20:45'},
        ],
    },
    {
        'name': 'Chennai to Coimbatore',
        'start_point': 'Chennai',
        'end_point': 'Coimbatore',
        'depo': 'Chennai Mofussil Depot',
        'stops': ['Koyambedu', 'Vellore', 'Salem', 'Erode', 'Coimbatore'],
        'services': [
            {'bus_no': 377, 'model': 'Volvo Sleeper', 'dep': '21:00', 'arr': '05:30', 'dest': '05:15'},
            {'bus_no': 389, 'model': 'Scania Intercity', 'dep': '09:00', 'arr': '17:30', 'dest': '17:15'},
        ],
    },
    {
        'name': 'Kolkata to Durgapur',
        'start_point': 'Kolkata',
        'end_point': 'Durgapur',
        'depo': 'Esplanade Depot',
        'stops': ['Esplanade', 'Dankuni', 'Burdwan', 'Panagarh', 'Durgapur'],
        'services': [
            {'bus_no': 402, 'model': 'Tata Marcopolo', 'dep': '06:30', 'arr': '11:00', 'dest': '10:45'},
            {'bus_no': 415, 'model': 'Ashok Leyland JanBus', 'dep': '14:00', 'arr': '18:30', 'dest': '18:15'},
        ],
    },
    {
        'name': 'Hyderabad to Vijayawada',
        'start_point': 'Hyderabad',
        'end_point': 'Vijayawada',
        'depo': 'MGBS Hyderabad',
        'stops': ['MGBS', 'Suryapet', 'Kodad', 'Nandigama', 'Vijayawada'],
        'services': [
            {'bus_no': 426, 'model': 'Volvo Multi-Axle', 'dep': '07:30', 'arr': '13:00', 'dest': '12:45'},
            {'bus_no': 439, 'model': 'Tata Starbus', 'dep': '19:00', 'arr': '00:30', 'dest': '00:15'},
        ],
    },
    {
        'name': 'Lucknow to Kanpur',
        'start_point': 'Lucknow',
        'end_point': 'Kanpur',
        'depo': 'Alambagh Depot',
        'stops': ['Alambagh', 'Amausi', 'Unnao', 'Jajmau', 'Kanpur'],
        'services': [
            {'bus_no': 451, 'model': 'Ashok Leyland Viking', 'dep': '06:00', 'arr': '08:30', 'dest': '08:15'},
            {'bus_no': 462, 'model': 'Tata Marcopolo', 'dep': '17:00', 'arr': '19:30', 'dest': '19:15'},
        ],
    },
    {
        'name': 'Patna to Ranchi',
        'start_point': 'Patna',
        'end_point': 'Ranchi',
        'depo': 'Mithapur Depot',
        'stops': ['Mithapur', 'Jehanabad', 'Gaya', 'Hazaribagh', 'Ranchi'],
        'services': [
            {'bus_no': 478, 'model': 'Scania Intercity', 'dep': '08:00', 'arr': '15:00', 'dest': '14:45'},
            {'bus_no': 489, 'model': 'Ashok Leyland JanBus', 'dep': '22:00', 'arr': '05:00', 'dest': '04:45'},
        ],
    },
    {
        'name': 'Guwahati to Shillong',
        'start_point': 'Guwahati',
        'end_point': 'Shillong',
        'depo': 'Paltan Bazar Depot',
        'stops': ['Paltan Bazar', 'Jorabat', 'Umiam', 'Police Bazar', 'Shillong'],
        'services': [
            {'bus_no': 503, 'model': 'Tata Starbus', 'dep': '07:00', 'arr': '10:15', 'dest': '10:00'},
            {'bus_no': 514, 'model': 'Ashok Leyland Viking', 'dep': '15:30', 'arr': '18:45', 'dest': '18:30'},
        ],
    },
]

DRIVERS = [
    ('Prakash Solanki', '9876543210', 'GJ-01-D-1001'),
    ('Ashok Prajapati', '9876543211', 'GJ-01-D-1002'),
    ('Ramesh Patel', '9876543212', 'GJ-01-D-1003'),
    ('Mukesh Rabari', '9876543213', 'GJ-01-D-1004'),
    ('Sanjay Patel', '9876543214', 'GJ-01-D-1005'),
    ('Vijay Shah', '9876543215', 'GJ-01-D-1006'),
    ('Kiran Desai', '9876543216', 'GJ-01-D-1007'),
    ('Harsh Thakor', '9876543217', 'GJ-01-D-1008'),
]

CONDUCTORS = [
    ('Jignesh Shah', '9876500010', ''),
    ('Paresh Joshi', '9876500011', ''),
    ('Mahesh Chauhan', '9876500012', ''),
    ('Hitesh Patel', '9876500013', ''),
    ('Nilesh Thakor', '9876500014', ''),
    ('Anil Mehta', '9876500015', ''),
    ('Suresh Parmar', '9876500016', ''),
    ('Ketan Rana', '9876500017', ''),
]

CLEANERS = [
    ('Bharat Makwana', '9876400001', ''),
    ('Dilip Vaghela', '9876400002', ''),
    ('Suresh Parmar', '9876400003', ''),
    ('Kiran Chaudhary', '9876400004', ''),
    ('Raju Parmar', '9876400005', ''),
    ('Manoj Solanki', '9876400006', ''),
]


def parse_time(value):
    hour, minute = value.split(':')
    return time(int(hour), int(minute))


class Command(BaseCommand):
    help = 'Seed decent sample bus route and travel data for Gandhinagar / Gujarat area.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--days',
            type=int,
            default=7,
            help='Number of days from today to create bus services for (default: 7).',
        )
        parser.add_argument(
            '--past-days',
            type=int,
            default=30,
            help='How far back to pick random past dates from (default: 30).',
        )
        parser.add_argument(
            '--random-past-count',
            type=int,
            default=12,
            help='How many random past dates to create (default: 12).',
        )
        parser.add_argument(
            '--seed',
            type=int,
            default=42,
            help='Random seed so past dates stay consistent across runs (default: 42).',
        )

    def handle(self, *args, **options):
        days = options['days']
        past_days = options['past_days']
        random_past_count = options['random_past_count']
        random.seed(options['seed'])

        today = date.today()
        future_dates = [today + timedelta(days=offset) for offset in range(days)]

        past_pool = [today - timedelta(days=offset) for offset in range(1, past_days + 1)]
        count = min(random_past_count, len(past_pool))
        random_past_dates = sorted(random.sample(past_pool, count))

        service_dates = sorted(set(random_past_dates + future_dates))

        drivers = self._seed_staff(Staff.Role.DRIVER, DRIVERS)
        conductors = self._seed_staff(Staff.Role.CONDUCTOR, CONDUCTORS)
        cleaners = self._seed_staff(Staff.Role.CLEANER, CLEANERS)

        routes_created = 0
        buses_created = 0
        assignments_created = 0

        staff_index = 0
        include_times = bus_has_time_fields()

        for route_data in ROUTES:
            route, created = Route.objects.get_or_create(
                name=route_data['name'],
                defaults={
                    'start_point': route_data['start_point'],
                    'end_point': route_data['end_point'],
                },
            )
            if created:
                routes_created += 1

            for number, stop_name in enumerate(route_data['stops'], start=1):
                RouteStop.objects.get_or_create(
                    route=route,
                    stop_number=number,
                    defaults={'stop_name': stop_name},
                )

            for service in route_data['services']:
                for service_date in service_dates:
                    defaults = {
                        'chassis_no': f"CH{service['bus_no']:04d}{service_date.strftime('%m%d')}",
                        'model': service['model'],
                        'route': route,
                        'depo': route_data['depo'],
                    }
                    if include_times:
                        defaults.update({
                            'departure_time': parse_time(service['dep']),
                            'arrival_time': parse_time(service['arr']),
                            'pickup_location': route_data['depo'],
                            'destination_reaching_time': parse_time(service['dest']),
                        })

                    bus, created = Bus.objects.get_or_create(
                        bus_no=service['bus_no'],
                        date=service_date,
                        defaults=defaults,
                    )
                    if created:
                        buses_created += 1

                    driver = drivers[staff_index % len(drivers)]
                    conductor = conductors[staff_index % len(conductors)]
                    cleaner = cleaners[staff_index % len(cleaners)]
                    staff_index += 1

                    _, assignment_created = DailyAssignment.objects.get_or_create(
                        date=service_date,
                        bus=bus,
                        defaults={
                            'driver': driver,
                            'conductor': conductor,
                            'cleaner': cleaner,
                        },
                    )
                    if assignment_created:
                        assignments_created += 1

        self.stdout.write(self.style.SUCCESS(
            f'Seed complete: {routes_created} new routes, {buses_created} new buses, '
            f'{assignments_created} new staff assignments.'
        ))
        self.stdout.write(
            f'Service dates used: {service_dates[0]} to {service_dates[-1]} '
            f'({len(service_dates)} dates, {len(random_past_dates)} random past dates).'
        )
        self.stdout.write(
            f'Total in DB — Routes: {Route.objects.count()}, '
            f'Buses: {Bus.objects.count()}, Staff: {Staff.objects.count()}'
        )

    def _seed_staff(self, role, people):
        staff_list = []
        for name, phone, license_no in people:
            staff, _ = Staff.objects.get_or_create(
                name=name,
                role=role,
                defaults={'phone': phone, 'license_no': license_no},
            )
            staff_list.append(staff)
        return staff_list
