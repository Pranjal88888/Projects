# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('Bus', '0002_remove_bus_cleaner_remove_bus_conductor_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='staff',
            name='bus_no',
            field=models.IntegerField(default=0),
        ),
    ]
