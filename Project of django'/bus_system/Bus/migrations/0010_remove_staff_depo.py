# Generated manually

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0009_staff_master_and_staff_on_bus'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='staff',
            name='depo',
        ),
    ]
