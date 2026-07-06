# Generated manually

from django.db import migrations, models
import django.db.models.deletion


def link_staff_to_bus(apps, schema_editor):
    Staff = apps.get_model('Bus', 'Staff')
    Bus = apps.get_model('Bus', 'Bus')
    for staff in Staff.objects.all():
        if staff.bus_no:
            bus = Bus.objects.filter(bus_no=staff.bus_no).first()
            if bus:
                staff.bus_id = bus.id
                staff.save(update_fields=['bus_id'])
    Staff.objects.filter(bus__isnull=True).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0007_add_date_to_bus_and_staff'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='dailyassignment',
            options={
                'ordering': ['-date', 'bus__bus_no'],
                'verbose_name': 'Driver on bus',
                'verbose_name_plural': 'Drivers on buses',
            },
        ),
        migrations.AddField(
            model_name='staff',
            name='bus',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='staff_records',
                to='Bus.bus',
            ),
        ),
        migrations.RunPython(link_staff_to_bus, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='staff',
            name='bus_no',
        ),
        migrations.AlterField(
            model_name='staff',
            name='bus',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='staff_records',
                to='Bus.bus',
            ),
        ),
        migrations.AlterField(
            model_name='staff',
            name='cleaner',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AlterField(
            model_name='staff',
            name='conductor',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AlterField(
            model_name='staff',
            name='driver',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AlterModelOptions(
            name='staff',
            options={
                'ordering': ['-date', 'bus__bus_no'],
                'verbose_name': 'Staff on bus',
                'verbose_name_plural': 'Staff on buses',
            },
        ),
        migrations.AlterUniqueTogether(
            name='staff',
            unique_together={('date', 'bus')},
        ),
    ]
