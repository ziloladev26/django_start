from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import *
from . import services
from django.contrib.auth import logout
from django.shortcuts import redirect



def home(request):
    return render(request, template_name='index.html')



def login_required_decorator(func):
    return login_required(func, login_url='login_page')


@login_required_decorator
def logout_page(request):
    logout(request)
    request.session.flush()
    return redirect("login_page")


def login_page(request):
    if request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, password=password, username=username)
        if user is not None:
            login(request, user)
            return redirect("home_page")

    return render(request, 'login.html')


@login_required_decorator
def home_page(request):
        ctx = {
            'counts': {
                'faculties': services.get_faculties().__len__(),
                'kafedras': services.get_kafedras().__len__(),
                'subjects': services.get_subjects().__len__(),
                'teachers': services.get_teacher_list().__len__(),
                'groups': services.get_group_list().__len__(),
                'students': services.get_student_list().__len__(),
            }
        }
        return render(request, 'index.html', ctx)


@login_required_decorator
def faculty_create(request):
    model = Faculty()
    form = FacultyForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created faculty: {request.POST.get('name')}"]
        request.session['actions']= actions
        faculty_count = request.session.get('faculty_count', 0)
        faculty_count += 1
        request.session['faculty_count'] = faculty_count
        return redirect('faculty_list')
    ctx = {
        "form": form
    }
    return render(request, 'faculty/form.html', ctx)


@login_required_decorator
def faculty_edit(request, pk):
    model = Faculty.objects.get(pk=pk)
    form = FacultyForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created faculty: {request.POST.get('name')}"]
        request.session['actions']= actions
        return redirect('faculty_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'faculty/form.html', {"model":model,"form":form})


@login_required_decorator
def faculty_delete(request, pk):
    model = Faculty.objects.get(pk=pk)
    model.delete()
    return redirect('faculty_list')


@login_required_decorator
def faculty_list(request):
    faculties = services.get_faculties()
    ctx = {
        "faculties": faculties
    }
    return render(request, 'faculty/list.html', ctx)


# KAFEDRA
@login_required_decorator
def kafedra_create(request):
    model = Kafedra()
    form = KafedraForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created kafedra: {request.POST.get('name')}"]
        request.session['actions'] = actions
        kafedra_count = request.session.get('kafedra_count', 0)
        kafedra_count +=1
        request.session['kafedra_count'] = kafedra_count


        return redirect('kafedra_list')
    ctx = {
        "form": form
    }
    return render(request, 'kafedra/form.html', ctx)


@login_required_decorator
def kafedra_edit(request, pk):
    model = Kafedra.objects.get(pk=pk)
    form = KafedraForm(request.POST,instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created kafedra: {request.POST.get('name')}"]
        request.session['actions'] = actions
        return redirect('kafedra_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'kafedra/form.html',{"model":model,"form":form})


@login_required_decorator
def kafedra_delete(request, pk):
    model = Kafedra.objects.get(pk=pk)
    model.delete()
    return redirect('kafedra_list')


@login_required_decorator
def kafedra_list(request):
    kafedras = services.get_kafedras()
    ctx = {
        "kafedras": kafedras
    }
    return render(request, 'kafedra/list.html', ctx)

# Create your views here.

@login_required_decorator
def subject_create(request):
    model = Subject()
    form = SubjectForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created subject: {request.POST.get('name')}"]
        request.session['actions'] = actions
        subject_count = request.session.get('subject_count', 0)
        subject_count += 1
        request.session['subject_count'] = subject_count
        return redirect('subject_list')
    ctx = {
        "form": form
    }
    return render(request, 'subject/form.html', ctx)

@login_required_decorator
def subject_edit(request, pk):
    model = Subject.objects.get(pk=pk)
    form = SubjectForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created subject: {request.POST.get('name')}"]
        request.session['actions'] = actions
        return redirect('subject_list')
    ctx = {
        "model": model,
    }
    return render(request, 'subject/form.html', {"model":model,"form":form})

@login_required_decorator
def subject_delete(request, pk):
    model = Subject.objects.get(pk=pk)
    model.delete()
    return redirect('subject_list')


@login_required_decorator
def subject_list(request):
    subject_list = services.get_subject_list()
    ctx = {
        "subject_list": subject_list
    }
    return render(request, 'subject/list.html', ctx)

@login_required_decorator
def teacher_create(request):
    model = Teacher()
    form = TeacherForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created teacher: {request.POST.get('name')}"]
        request.session['actions'] = actions
        teacher_count = request.session.get('teacher_count', 0)
        teacher_count += 1
        request.session['teacher_count'] = teacher_count
        return redirect('teacher_list')
    ctx = {
        "form": form
    }
    return render(request, 'teacher/form.html', ctx)

@login_required_decorator
def teacher_edit(request, pk):
    model = Teacher.objects.get(pk=pk)
    form = TeacherForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created teacher: {request.POST.get('name')}"]
        request.session['actions'] = actions
        return redirect('teacher_list')
    ctx = {
        "model": model,
    }
    return render(request, 'teacher/form.html', {"model":model,"form":form})

@login_required_decorator
def teacher_delete(request, pk):
    model = Teacher.objects.get(pk=pk)
    model.delete()
    return redirect('teacher_list')

@login_required_decorator
def teacher_list(request):
    teacher_list = services.get_teacher_list()
    ctx = {
        "teacher_list": teacher_list
    }
    return render(request, 'teacher/list.html', ctx)

@login_required_decorator
def group_create(request):
    model = Group()
    form = GroupForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created group: {request.POST.get('name')}"]
        request.session['actions'] = actions
        group_count = request.session.get('group_count', 0)
        group_count += 1
        request.session['group_count'] = group_count
        return redirect('group_list')
    ctx = {
        "form": form

    }
    return render(request, 'group/form.html', ctx)

@login_required_decorator
def group_edit(request, pk):
    model = Group.objects.get(pk=pk)
    form = GroupForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created group: {request.POST.get('name')}"]
        request.session['actions'] = actions
        return redirect('group_list')
    ctx = {
        "form": form
    }
    return render(request, 'group/form.html', {"model":model,"form":form})

@login_required_decorator
def group_delete(request, pk):
    model = Group.objects.get(pk=pk)
    model.delete()
    return redirect('group_list')

@login_required_decorator
def group_list(request):
    group_list = services.get_group_list()
    ctx = {
        "group_list": group_list
    }
    return render(request, 'group/list.html', ctx)


@login_required_decorator
def student_create(request):
    model = Student()
    form = StudentForm(request.POST or None,request.FILES or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created student: {request.POST.get('name')}"]
        request.session['actions'] = actions
        student_count = request.session.get('student_count', 0)
        student_count += 1
        request.session['student_count'] = student_count
        return redirect('student_list')
    ctx = {
        "model": model,
        "form": form

    }
    return render(request, 'student/form.html', ctx)


@login_required_decorator
def student_edit(request, pk):
    model = Student.objects.get(pk=pk)
    form = StudentForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created student: {request.POST.get('name')}"]
        request.session['actions'] = actions
        return redirect('student_list')
    ctx = {
        "form": form
    }
    return render(request, 'student/form.html', {"model":model,"form":form})

@login_required_decorator
def student_delete(request, pk):
    model = Student.objects.get(pk=pk)
    model.delete()
    return redirect('student_list')

@login_required_decorator
def student_list(request):
    student_list = services.get_student_list()
    ctx = {
        "student_list": student_list
    }
    return render(request, 'student/list.html', ctx)


@login_required_decorator
def account_page(request):
    current = {
        'faculty': Faculty.objects.count(),
        'kafedra': Kafedra.objects.count(),
        'subject': Subject.objects.count(),
        'teacher': Teacher.objects.count(),
        'group': Group.objects.count(),
        'student': Student.objects.count(),
    }
    seen = request.session.get('account_seen_counts', current)
    diffs = {k: max(current[k] - seen.get(k, current[k]), 0) for k in current}
    request.session['account_seen_counts'] = current

    context = {
        'counts': current,
        'diffs': diffs,
        'latest_faculties': Faculty.objects.order_by('-id')[:6],
        'latest_kafedras': Kafedra.objects.order_by('-id')[:6],
        'latest_subjects': Subject.objects.order_by('-id')[:6],
        'latest_teachers': Teacher.objects.order_by('-id')[:6],
        'latest_groups': Group.objects.order_by('-id')[:6],
        'latest_students': Student.objects.order_by('-id')[:6],
    }
    return render(request, 'account.html', context)