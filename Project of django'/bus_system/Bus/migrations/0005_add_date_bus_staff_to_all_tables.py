# Generated manually

from datetime import date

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


def restore_staff_bus_no(apps, schema_editor):
    Staff = apps.get_model('Bus', 'Staff')
    for staff in Staff.objects.select_related('bus').all():
        if staff.bus_id:
            staff.bus_no = staff.bus.bus_no
            staff.save(update_fields=['bus_no'])


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0004_dailyassignment_alter_bus_depo_alter_bus_model_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='bus',
            name='cleaner',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AddField(
            model_name='bus',
            name='conductor',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AddField(
            model_name='bus',
            name='date',
            field=models.DateField(default=date.today),
        ),
        migrations.AddField(
            model_name='bus',
            name='driver',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AddField(
            model_name='staff',
            name='date',
            field=models.DateField(default=date.today),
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
        migrations.AlterModelOptions(
            name='bus',
            options={'verbose_name_plural': 'Buses'},
        ),
        migrations.AlterModelOptions(
            name='staff',
            options={'ordering': ['-date', 'bus__bus_no'], 'verbose_name_plural': 'Staff'},
        ),
        migrations.AlterUniqueTogether(
            name='staff',
            unique_together={('date', 'bus')},
        ),
    ]
