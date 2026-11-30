from django.db import migrations, models

KRA_PIN = 'P052600653A'


def set_kra_pin(apps, schema_editor):
    apps.get_model('pages', 'SiteSettings').objects.update(kra_pin=KRA_PIN)


class Migration(migrations.Migration):

    dependencies = [
        ('pages', '0020_whatsapp_number'),
    ]

    operations = [
        migrations.AlterField(
            model_name='sitesettings',
            name='kra_pin',
            field=models.CharField(blank=True, default=KRA_PIN, help_text='Shown on quotations', max_length=20, verbose_name='KRA PIN'),
        ),
        migrations.RunPython(set_kra_pin, migrations.RunPython.noop),
    ]
