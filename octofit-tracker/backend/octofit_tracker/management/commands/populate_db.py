from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from djongo import models

from django.conf import settings
from pymongo import MongoClient

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Conexión directa a MongoDB para crear índice único en email
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()
        db.users.create_index([('email', 1)], unique=True)

        # Datos de ejemplo
        teams = [
            {'name': 'Marvel', 'description': 'Equipo Marvel'},
            {'name': 'DC', 'description': 'Equipo DC'}
        ]
        teams_ids = db.teams.insert_many(teams).inserted_ids

        users = [
            {'name': 'Spider-Man', 'email': 'spiderman@marvel.com', 'team': 'Marvel'},
            {'name': 'Iron Man', 'email': 'ironman@marvel.com', 'team': 'Marvel'},
            {'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'team': 'DC'},
            {'name': 'Batman', 'email': 'batman@dc.com', 'team': 'DC'}
        ]
        db.users.insert_many(users)

        activities = [
            {'user': 'spiderman@marvel.com', 'activity': 'Correr', 'duration': 30},
            {'user': 'ironman@marvel.com', 'activity': 'Nadar', 'duration': 45},
            {'user': 'wonderwoman@dc.com', 'activity': 'Bicicleta', 'duration': 60},
            {'user': 'batman@dc.com', 'activity': 'Entrenamiento', 'duration': 50}
        ]
        db.activities.insert_many(activities)

        leaderboard = [
            {'user': 'spiderman@marvel.com', 'points': 100},
            {'user': 'ironman@marvel.com', 'points': 90},
            {'user': 'wonderwoman@dc.com', 'points': 110},
            {'user': 'batman@dc.com', 'points': 95}
        ]
        db.leaderboard.insert_many(leaderboard)

        workouts = [
            {'name': 'Cardio Marvel', 'suggested_for': 'Marvel'},
            {'name': 'Fuerza DC', 'suggested_for': 'DC'}
        ]
        db.workouts.insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db poblada con datos de prueba.'))
