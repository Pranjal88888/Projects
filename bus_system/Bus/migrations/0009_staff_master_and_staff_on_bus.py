# Generated manually

from django.db import migrations, models
import django.db.models.deletion


def get_or_create_staff(Staff, name, role, depo=''):
    name = (name or '').strip()
    if not name:
        return None

    staff = Staff.objects.filter(name__iexact=name, role=role).first()
    if staff:
        return staff

    return Staff.objects.create(name=name, role=role, depo=depo or '')


def migrate_staff_names_to_people(apps, schema_editor):
    Staff = apps.get_model('Bus', 'Staff')
    StaffAssignmentOld = apps.get_model('Bus', 'StaffAssignmentOld')
    DailyAssignment = apps.get_model('Bus', 'DailyAssignment')

    for old in StaffAssignmentOld.objects.select_related('bus').all():
        assignment, created = DailyAssignment.objects.get_or_create(
            date=old.date,
            bus_id=old.bus_id,
            defaults={
                'driver': old.driver,
                'conductor': old.conductor,
                'cleaner': old.cleaner,
            },
        )
        if not created:
            update_fields = []
            if old.driver and not assignment.driver:
                assignment.driver = old.driver
                update_fields.append('driver')
            if old.conductor and not assignment.conductor:
                assignment.conductor = old.conductor
                update_fields.append('conductor')
            if old.cleaner and not assignment.cleaner:
                assignment.cleaner = old.cleaner
                update_fields.append('cleaner')
            if update_fields:
                assignment.save(update_fields=update_fields)

    for assignment in DailyAssignment.objects.select_related('bus').all():
        depo = assignment.bus.depo if assignment.bus_id else ''
        driver = get_or_create_staff(Staff, assignment.driver, 'driver', depo)
        conductor = get_or_create_staff(Staff, assignment.conductor, 'conductor', depo)
        cleaner = get_or_create_staff(Staff, assignment.cleaner, 'cleaner', depo)

        assignment.driver_staff_id = driver.id if driver else None
        assignment.conductor_staff_id = conductor.id if conductor else None
        assignment.cleaner_staff_id = cleaner.id if cleaner else None
        assignment.save(update_fields=['driver_staff', 'conductor_staff', 'cleaner_staff'])


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0008_link_staff_to_bus_driver_tracking'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='Staff',
            new_name='StaffAssignmentOld',
        ),
        migrations.CreateModel(
            name='Staff',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('role', models.CharField(choices=[('driver', 'Driver'), ('conductor', 'Conductor'), ('cleaner', 'Cleaner')], max_length=20)),
                ('phone', models.CharField(blank=True, default='', max_length=20)),
                ('license_no', models.CharField(blank=True, default='', max_length=50)),
                ('depo', models.CharField(blank=True, default='', max_length=100)),
            ],
            options={
                'verbose_name_plural': 'Staff',
                'ordering': ['role', 'name'],
            },
        ),
        migrations.AlterModelOptions(
            name='dailyassignment',
            options={
                'ordering': ['-date', 'bus__bus_no'],
                'verbose_name': 'Staff on bus',
                'verbose_name_plural': 'Staff on buses',
            },
        ),
        migrations.AddField(
            model_name='dailyassignment',
            name='driver_staff',
            field=models.ForeignKey(blank=True, limit_choices_to={'role': 'driver'}, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='driver_assignments', to='Bus.staff'),
        ),
        migrations.AddField(
            model_name='dailyassignment',
            name='conductor_staff',
            field=models.ForeignKey(blank=True, limit_choices_to={'role': 'conductor'}, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='conductor_assignments', to='Bus.staff'),
        ),
        migrations.AddField(
            model_name='dailyassignment',
            name='cleaner_staff',
            field=models.ForeignKey(blank=True, limit_choices_to={'role': 'cleaner'}, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='cleaner_assignments', to='Bus.staff'),
        ),
        migrations.RunPython(migrate_staff_names_to_people, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='dailyassignment',
            name='driver',
        ),
        migrations.RemoveField(
            model_name='dailyassignment',
            name='conductor',
        ),
        migrations.RemoveField(
            model_name='dailyassignment',
            name='cleaner',
        ),
        migrations.RenameField(
            model_name='dailyassignment',
            old_name='driver_staff',
            new_name='driver',
        ),
        migrations.RenameField(
            model_name='dailyassignment',
            old_name='conductor_staff',
            new_name='conductor',
        ),
        migrations.RenameField(
            model_name='dailyassignment',
            old_name='cleaner_staff',
            new_name='cleaner',
        ),
        migrations.DeleteModel(
            name='StaffAssignmentOld',
        ),
    ]
