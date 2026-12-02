from django.core.management.base import BaseCommand
from workouts.models import Equipment, Trainer, Workout


class Command(BaseCommand):
    help = 'Sample equipment, trainers aur workouts bana deta hai'

    def handle(self, *args, **options):
        equipment = {}
        for name in ['Resistance Band', 'Free Weights', 'Exercise Mat']:
            obj, _ = Equipment.objects.get_or_create(name=name)
            equipment[name] = obj

        trainers = {}
        trainer_data = [
            ('Clara Moretti', 'Yoga & Mobility',
             'Clara ne 10 saal yoga sikhaya hai aur slow, mindful movement par focus karti hain.'),
            ('Maya Bennett', 'Pilates & Core',
             'Maya core strength aur posture ki mahir hain, beginners ke liye behtareen.'),
            ('Daniel Reyes', 'Strength & Conditioning',
             'Daniel strength training aur boxing mein 8 saal ka tajurba rakhte hain.'),
        ]
        for name, spec, bio in trainer_data:
            obj, _ = Trainer.objects.get_or_create(
                name=name, defaults={'specialization': spec, 'bio': bio}
            )
            trainers[name] = obj

        mat = 'Exercise Mat'
        band = 'Resistance Band'
        weights = 'Free Weights'

        workouts = [
            ('Serene Slow Flow', 'yoga', 'beginner', 25, 120, 'Clara Moretti', [mat], True,
             'Narm, dheemi yoga flow jo jism ko khol de aur zehan ko sukoon de.',
             'Mat par aaram se baithein\nGehri saans lein, 5 baar\nCat-Cow stretch, 10 baar\nDownward Dog, 30 second\nChild pose mein aaram karein'),
            ('Wild Heart Flow', 'yoga', 'intermediate', 30, 180, 'Clara Moretti', [mat], True,
             'Tez rafter wali vinyasa flow jo stamina aur balance dono banati hai.',
             'Sun Salutation A, 5 round\nWarrior I aur II, har taraf 30 second\nTriangle pose, har taraf 30 second\nBridge pose, 1 minute\nShavasana, 3 minute'),
            ('Core & Balance', 'pilates', 'intermediate', 20, 150, 'Maya Bennett', [mat, band], True,
             'Core ko mazboot karne wali pilates routine, resistance band ke saath.',
             'The Hundred, 1 minute\nRoll Up, 10 baar\nLeg Circles, har taraf 10 baar\nPlank, 45 second\nSide Plank, har taraf 30 second'),
            ('Beyond Stretch', 'yoga', 'beginner', 15, 70, 'Clara Moretti', [mat], False,
             'Chhoti si stretching routine, subah ya sone se pehle ke liye.',
             'Neck rolls, 30 second\nShoulder stretch, har taraf 30 second\nSeated forward fold, 1 minute\nHip opener, har taraf 1 minute\nGehri saans lein'),
            ('Iron Foundations', 'strength', 'beginner', 30, 240, 'Daniel Reyes', [weights], True,
             'Strength training ki buniyad: squat, press aur row sahi form ke saath.',
             'Warm up, 5 minute\nGoblet Squat, 3 set x 10\nDumbbell Press, 3 set x 10\nBent Over Row, 3 set x 10\nCool down stretch, 5 minute'),
            ('Pulse Cardio Burn', 'cardio', 'advanced', 35, 380, 'Daniel Reyes', [], False,
             'Tez interval cardio, bina kisi equipment ke, jo calories jala de.',
             'Jumping Jacks, 45 second\nHigh Knees, 45 second\nBurpees, 30 second\nMountain Climbers, 45 second\n4 round dohrayein'),
            ('Boxing Basics', 'boxing', 'beginner', 25, 260, 'Daniel Reyes', [], False,
             'Boxing ki buniyadi punches aur footwork, shuru karne walon ke liye.',
             'Stance aur footwork, 3 minute\nJab aur Cross, 3 minute\nHook, 3 minute\nCombination drills, 5 minute\nCool down'),
            ('Band Strength Flow', 'strength', 'intermediate', 30, 210, 'Maya Bennett', [band], False,
             'Resistance band se poore jism ki strength, ghar par aasani se.',
             'Band Squat, 3 set x 12\nBand Row, 3 set x 12\nBand Chest Press, 3 set x 12\nGlute Bridge, 3 set x 15\nStretch, 5 minute'),
        ]

        created = 0
        for (title, activity, level, minutes, cals, trainer_name, equip,
             featured, description, instructions) in workouts:
            workout, was_created = Workout.objects.get_or_create(
                title=title,
                defaults={
                    'description': description,
                    'instructions': instructions,
                    'activity_type': activity,
                    'level': level,
                    'duration_minutes': minutes,
                    'calories': cals,
                    'trainer': trainers[trainer_name],
                    'is_featured': featured,
                },
            )
            if was_created:
                workout.equipment.set([equipment[e] for e in equip])
                created += 1

        self.stdout.write(self.style.SUCCESS(f'Tayyar: {created} naye workouts bane.'))
        