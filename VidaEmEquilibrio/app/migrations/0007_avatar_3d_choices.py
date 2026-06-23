from django.db import migrations, models


def migrate_avatar_values(apps, schema_editor):
    Paciente = apps.get_model('app', 'Paciente')
    for paciente in Paciente.objects.all():
        paciente.avatar = 'female' if str(paciente.avatar) in {'2', '4', '6', '8'} else 'male'
        paciente.save(update_fields=['avatar'])


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0006_relato_humor'),
    ]

    operations = [
        migrations.AlterField(
            model_name='paciente',
            name='avatar',
            field=models.CharField(
                choices=[('male', 'Masculino'), ('female', 'Feminino')],
                default='male',
                max_length=10,
            ),
        ),
        migrations.RunPython(migrate_avatar_values, migrations.RunPython.noop),
    ]
