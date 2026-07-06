from django.db import models


class Route(models.Model):
    name = models.CharField(max_length=200)
    start_point = models.CharField(max_length=100, blank=True, default='')
    end_point = models.CharField(max_length=100, blank=True, default='')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='stops')
    stop_number = models.PositiveIntegerField()
    stop_name = models.CharField(max_length=100)

    class Meta:
        ordering = ['route', 'stop_number']
        unique_together = [['route', 'stop_number']]
        verbose_name = 'Route stop'
        verbose_name_plural = 'Route stops'

    def __str__(self):
        return f"{self.stop_number}. {self.stop_name}"


class Bus(models.Model):
    date = models.DateField()
    chassis_no = models.CharField(max_length=50)
    bus_no = models.IntegerField()
    model = models.CharField(max_length=100)
    route = models.ForeignKey(
        Route,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='buses',
    )
    depo = models.CharField(max_length=100)
    departure_time = models.TimeField(blank=True, null=True)
    arrival_time = models.TimeField(blank=True, null=True)
    pickup_location = models.CharField(max_length=100, blank=True, default='')
    destination_reaching_time = models.TimeField(blank=True, null=True)

    class Meta:
        ordering = ['-date', 'bus_no']

    def __str__(self):
        return f"Bus {self.bus_no}"

    @property
    def pickup_point(self):
        return self.pickup_location or self.depo


class Staff(models.Model):
    class Role(models.TextChoices):
        DRIVER = 'driver', 'Driver'
        CONDUCTOR = 'conductor', 'Conductor'
        CLEANER = 'cleaner', 'Cleaner'

    name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=Role.choices)
    phone = models.CharField(max_length=20, blank=True, default='')
    license_no = models.CharField(max_length=50, blank=True, default='')

    class Meta:
        ordering = ['role', 'name']
        verbose_name_plural = 'Staff'

    def __str__(self):
        return self.name


class DailyAssignment(models.Model):
    date = models.DateField()
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='assignments')
    driver = models.ForeignKey(
        Staff,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='driver_assignments',
        limit_choices_to={'role': Staff.Role.DRIVER},
    )
    conductor = models.ForeignKey(
        Staff,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='conductor_assignments',
        limit_choices_to={'role': Staff.Role.CONDUCTOR},
    )
    cleaner = models.ForeignKey(
        Staff,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='cleaner_assignments',
        limit_choices_to={'role': Staff.Role.CLEANER},
    )

    class Meta:
        ordering = ['-date', 'bus__bus_no']
        unique_together = [['date', 'bus']]
        verbose_name = 'Staff on bus'
        verbose_name_plural = 'Staff on buses'

    def __str__(self):
        return f"{self.date} — Bus {self.bus.bus_no} — {self.driver or 'No driver'}"
