from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Producto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=120)),
                ('categoria', models.CharField(choices=[('Herramientas', 'Herramientas'), ('Fijaciones', 'Fijaciones'), ('Pinturas', 'Pinturas'), ('Electricidad', 'Electricidad'), ('Plomería', 'Plomería')], max_length=50)),
                ('precio', models.PositiveIntegerField(help_text='Precio en CLP')),
                ('stock', models.PositiveIntegerField(default=0)),
            ],
            options={
                'ordering': ['id'],
            },
        ),
    ]
