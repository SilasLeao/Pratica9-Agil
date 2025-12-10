from django.core.management.base import BaseCommand
from faker import Faker
import random
from blog.models import Livro, Editora

class Command(BaseCommand):
    help = "Gera 100 livros usando Faker"

    def handle(self, *args, **kwargs):
        faker = Faker()

        if Editora.objects.count() == 0:
            for i in range(5):
                Editora.objects.create(nome=faker.company())

        editoras = list(Editora.objects.all())

        for _ in range(100):
            Livro.objects.create(
                ISBN=faker.isbn13(separator=""),
                titulo=faker.sentence(nb_words=4),
                publicacao=faker.date_between(start_date="-10y", end_date="today"),
                preco=round(random.uniform(10, 200), 2),
                estoque=random.randint(0, 50),
                editora=random.choice(editoras)
            )

        self.stdout.write(self.style.SUCCESS("100 livros criados com sucesso!"))
