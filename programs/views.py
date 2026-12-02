
from django.shortcuts import render, get_object_or_404
from .models import Program


def program_list(request):
    programs = Program.objects.prefetch_related('days').all()

    context = {
        'programs': programs,
    }

    return render(
        request,
        'programs/program_list.html',
        context
    )


def program_detail(request, pk):
    program = get_object_or_404(
        Program.objects.prefetch_related(
            'days__workout',
            'days__workout__trainer',
            'days__workout__equipment',
        ),
        pk=pk
    )

    context = {
        'program': program,
        'program_days': program.days.all(),
    }

    return render(
        request,
        'programs/program_detail.html',
        context
    )
