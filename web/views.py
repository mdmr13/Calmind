from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Evaluacion
from .fuzzy_system import evaluar_bienestar


def inicio(request):
    return render(request, 'web/index.html')


def login(request):

    if request.user.is_authenticated:
        return redirect('panel')

    error = None

    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        password = request.POST.get('password')

        usuario_autenticado = authenticate(
            request,
            username=usuario,
            password=password
        )

        if usuario_autenticado is not None:
            auth_login(request, usuario_autenticado)
            return redirect('panel')
        else:
            error = 'Usuario o contraseña incorrectos.'

    return render(request, 'web/login.html', {'error': error})


def registro(request):

    if request.user.is_authenticated:
        return redirect('panel')

    errores = []

    if request.method == 'POST':

        usuario = request.POST.get('usuario', '').strip()
        correo = request.POST.get('correo', '').strip()
        password = request.POST.get('password', '')
        confirmar_password = request.POST.get('confirmar_password', '')

        if not usuario:
            errores.append('El nombre de usuario es obligatorio.')

        elif User.objects.filter(username__iexact=usuario).exists():
            errores.append('Ese nombre de usuario ya está registrado.')

        if not correo:
            errores.append('El correo electrónico es obligatorio.')

        elif User.objects.filter(email__iexact=correo).exists():
            errores.append('Ese correo electrónico ya está registrado.')

        if len(password) < 8:
            errores.append('La contraseña debe tener al menos 8 caracteres.')

        if password != confirmar_password:
            errores.append('Las contraseñas no coinciden.')

        if not errores:

            nuevo_usuario = User.objects.create_user(
                username=usuario,
                email=correo,
                password=password
            )

            auth_login(request, nuevo_usuario)

            return redirect('panel')

    return render(
        request,
        'web/registro.html',
        {
            'errores': errores,
            'usuario': request.POST.get('usuario', ''),
            'correo': request.POST.get('correo', ''),
        }
    )


def salir(request):
    auth_logout(request)
    return redirect('login')


@login_required
def panel(request):

    evaluaciones = Evaluacion.objects.filter(
        usuario=request.user
    ).order_by('-fecha')

    contexto = {
        'usuarios': 1248,
        'ventas': 84300,
        'ultima_evaluacion': evaluaciones.first(),
        'total_evaluaciones': evaluaciones.count(),
    }

    return render(request, 'web/panel.html', contexto)


@login_required
def cuestionario(request):

    if request.method == 'POST':

        try:
            respuestas_estres = []

            for numero in range(1, 11):

                valor = request.POST.get(f'estres_{numero}', '').strip()

                if valor == '':
                    raise ValueError(
                        f'Falta contestar la pregunta {numero} de estrés.'
                    )

                respuesta = int(valor)

                if respuesta < 0 or respuesta > 4:
                    raise ValueError(
                        f'La respuesta de la pregunta {numero} debe estar entre 0 y 4.'
                    )

                respuestas_estres.append(respuesta)

            valor_descanso = request.POST.get('descanso', '').strip()
            valor_carga = request.POST.get('carga_academica', '').strip()

            if valor_descanso == '':
                raise ValueError('Debes seleccionar la calidad de tu descanso.')

            if valor_carga == '':
                raise ValueError('Debes seleccionar tu carga académica.')

            descanso = int(valor_descanso)
            carga_academica = int(valor_carga)

            if descanso < 0 or descanso > 10:
                raise ValueError(
                    'La calidad del descanso debe estar entre 0 y 10.'
                )

            if carga_academica < 0 or carga_academica > 10:
                raise ValueError(
                    'La carga académica debe estar entre 0 y 10.'
                )

        except ValueError as error:

            mensaje_error = str(error)

            if not mensaje_error:
                mensaje_error = 'Las respuestas deben contener valores numéricos válidos.'

            return render(
                request,
                'web/cuestionario.html',
                {'error': mensaje_error}
            )

        puntaje_estres = 0

        for numero, respuesta in enumerate(respuestas_estres, start=1):

            if numero in [4, 5, 7, 8]:
                puntaje_estres += 4 - respuesta
            else:
                puntaje_estres += respuesta

        try:
            resultado_difuso = evaluar_bienestar(
                puntaje_estres,
                descanso,
                carga_academica
            )

        except ValueError as error:

            return render(
                request,
                'web/cuestionario.html',
                {'error': str(error)}
            )

        Evaluacion.objects.create(
            usuario=request.user,
            estres_1=respuestas_estres[0],
            estres_2=respuestas_estres[1],
            estres_3=respuestas_estres[2],
            estres_4=respuestas_estres[3],
            estres_5=respuestas_estres[4],
            estres_6=respuestas_estres[5],
            estres_7=respuestas_estres[6],
            estres_8=respuestas_estres[7],
            estres_9=respuestas_estres[8],
            estres_10=respuestas_estres[9],
            descanso=descanso,
            carga_academica=carga_academica,
            puntaje_estres=puntaje_estres,
            valor_orientacion=resultado_difuso['valor'],
            clasificacion=resultado_difuso['etiqueta']
        )

        return render(
            request,
            'web/cuestionario.html',
            {
                'mensaje': '¡Tus respuestas se guardaron correctamente!',
                'puntaje_estres': puntaje_estres,
                'resultado_difuso': resultado_difuso,
            }
        )

    return render(request, 'web/cuestionario.html')


@login_required
def recomendaciones(request):

    ultima_evaluacion = Evaluacion.objects.filter(
        usuario=request.user
    ).order_by('-fecha').first()

    if ultima_evaluacion is None:
        return redirect('cuestionario')

    return render(
        request,
        'web/recomendaciones.html',
        {'evaluacion': ultima_evaluacion}
    )


@login_required
def historial(request):

    evaluaciones = Evaluacion.objects.filter(
        usuario=request.user
    ).order_by('-fecha')

    return render(
        request,
        'web/historial.html',
        {'evaluaciones': evaluaciones}
    )


def aviso(request):
    return render(request, 'web/aviso.html')
