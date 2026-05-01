from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create(username='testuser', email='test@example.com', first_name='Test', last_name='User')
        self.assertEqual(str(user), 'testuser')

class TeamModelTest(TestCase):
    def test_create_team(self):
        user = User.objects.create(username='member', email='member@example.com', first_name='Member', last_name='One')
        team = Team.objects.create(name='Team1')
        team.members.add(user)
        self.assertEqual(str(team), 'Team1')

class ActivityModelTest(TestCase):
    def test_create_activity(self):
        activity = Activity.objects.create(name='Running', description='Run fast')
        self.assertEqual(str(activity), 'Running')

class WorkoutModelTest(TestCase):
    def test_create_workout(self):
        user = User.objects.create(username='athlete', email='athlete@example.com', first_name='Ath', last_name='Lete')
        activity = Activity.objects.create(name='Cycling', description='Ride bike')
        workout = Workout.objects.create(user=user, activity=activity, duration=30, calories=200)
        self.assertIn('athlete', str(workout))

class LeaderboardModelTest(TestCase):
    def test_create_leaderboard(self):
        user = User.objects.create(username='champ', email='champ@example.com', first_name='Champ', last_name='Ion')
        leaderboard = Leaderboard.objects.create(user=user, total_calories=1000, total_duration=120)
        self.assertIn('champ', str(leaderboard))
