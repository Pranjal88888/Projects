# Generated manually

from datetime import date

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0006_revert_date_bus_staff_on_bus_and_staff'),
    ]

    operations = [
        migrations.AddField(
            model_name='bus',
            name='date',
            field=models.DateField(default=date.today),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='staff',
            name='date',
            field=models.DateField(default=date.today),
            preserve_default=False,
        ),
        migrations.AlterModelOptions(
            name='bus',
            options={'ordering': ['-date', 'bus_no']},
        ),
        migrations.AlterModelOptions(
            name='staff',
            options={'ordering': ['-date', 'bus_no']},
        ),
    ]
