from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    # Parallel branches both added User.photo. Fresh databases need it once.
    replaces = [
        ('trips', '0004_trip_driver'),
        ('trips', '0004_user_photo'),
        ('trips', '0005_user_photo'),
        ('trips', '0006_merge_20210226_1021'),
    ]

    dependencies = [
        ('trips', '0003_trip_driver_rider'),
    ]

    operations = [
        migrations.AddField(
            model_name='trip',
            name='driver',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='trips_as_driver', to='trips.User'),
        ),
        migrations.AddField(
            model_name='user',
            name='photo',
            field=models.ImageField(blank=True, null=True, upload_to='photos'),
        ),
    ]
