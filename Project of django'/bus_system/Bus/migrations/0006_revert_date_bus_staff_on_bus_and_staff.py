# Generated manually

from django.db import migrations, models
import django.db.models.deletion


def restore_staff_bus_no(apps, schema_editor):
    Staff = apps.get_model('Bus', 'Staff')
    for staff in Staff.objects.select_related('bus').all():
        if staff.bus_id:
            staff.bus_no = staff.bus.bus_no
            staff.save(update_fields=['bus_no'])


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0005_add_date_bus_staff_to_all_tables'),
    ]

    operations = [
        migrations.AlterUniqueTogether(
            name='staff',
            unique_together=set(),
        ),
        migrations.AlterModelOptions(
            name='staff',
            options={},
        ),
        migrations.AlterModelOptions(
            name='bus',
            options={},
        ),
        migrations.AddField(
            model_name='staff',
            name='bus_no',
            field=models.IntegerField(default=0),
        ),
        migrations.RunPython(restore_staff_bus_no, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='staff',
            name='bus',
        ),
        migrations.RemoveField(
            model_name='staff',
            name='date',
        ),
        migrations.RemoveField(
            model_name='bus',
            name='cleaner',
        ),
        migrations.RemoveField(
            model_name='bus',
            name='conductor',
        ),
        migrations.RemoveField(
            model_name='bus',
            name='date',
        ),
        migrations.RemoveField(
            model_name='bus',
            name='driver',
        ),
    ]
