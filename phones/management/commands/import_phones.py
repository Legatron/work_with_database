import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as csvfile:
            phone_reader = csv.reader(csvfile, delimiter=';')
            # пропускаем заголовок
            next(phone_reader)

            for line in phone_reader:
                # Создаем запись в базе данных для каждого телефона
                phone = Phone(
                    id=int(line[0]),
                    name=line[1],
                    image=line[2],
                    price=float(line[3]),
                    release_date=datetime.strptime(line[4], '%Y-%m-%d').date(),
                    lte_exists=line[5] == 'True'
                )
                # Сохраняем модель (при этом автоматически генерируется slug)
                phone.save()

                # Выводим информацию о добавленном телефоне
                self.stdout.write(f'Successfully added phone: {phone.name}')

        self.stdout.write(self.style.SUCCESS('All phones have been imported successfully'))