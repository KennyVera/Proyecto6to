from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.contrib import messages
from .models import (
    ReporteCrimen, TipoDelito, DistritoPolicial,
    AreaComunitaria, FbiClasificacion, UbicacionTipo,
    DireccionGeografica, Sospechoso
)


def dashboard(request):
    total_crimenes   = ReporteCrimen.objects.count()
    total_arrestos   = ReporteCrimen.objects.filter(arrest=True).count()
    total_domesticos = ReporteCrimen.objects.filter(domestic=True).count()
    pct_arresto = round(total_arrestos * 100 / total_crimenes, 2) if total_crimenes else 0

    crimenes_por_tipo = (
        ReporteCrimen.objects
        .values('iucr__primary_type')
        .annotate(total=Count('reporte_id'))
        .order_by('-total')[:10]
    )
    crimenes_por_distrito = (
        ReporteCrimen.objects
        .values('distrito__nombre_distrito')
        .annotate(total=Count('reporte_id'))
        .order_by('-total')[:10]
    )
    crimenes_por_anio = (
        ReporteCrimen.objects
        .values('anio')
        .annotate(total=Count('reporte_id'))
        .order_by('anio')
    )

    context = {
        'total_crimenes':       total_crimenes,
        'total_arrestos':       total_arrestos,
        'total_domesticos':     total_domesticos,
        'pct_arresto':          pct_arresto,
        'crimenes_por_tipo':    crimenes_por_tipo,
        'crimenes_por_distrito':crimenes_por_distrito,
        'crimenes_por_anio':    crimenes_por_anio,
    }
    return render(request, 'crimes/dashboard.html', context)


def lista_crimenes(request):
    query      = request.GET.get('q', '')
    distrito_id = request.GET.get('distrito', '')
    anio       = request.GET.get('anio', '')
    arrest     = request.GET.get('arrest', '')

    crimenes = ReporteCrimen.objects.select_related(
        'iucr', 'distrito', 'community_area', 'ubicacion_tipo'
    ).order_by('-fecha_hora')

    if query:
        crimenes = crimenes.filter(
            Q(case_number__icontains=query) |
            Q(iucr__primary_type__icontains=query)
        )
    if distrito_id:
        crimenes = crimenes.filter(distrito__distrito_id=distrito_id)
    if anio:
        crimenes = crimenes.filter(anio=anio)
    if arrest:
        crimenes = crimenes.filter(arrest=(arrest == 'true'))

    paginator = Paginator(crimenes, 50)
    page      = request.GET.get('page', 1)
    crimenes_paginados = paginator.get_page(page)

    distritos = DistritoPolicial.objects.all().order_by('nombre_distrito')
    anios     = ReporteCrimen.objects.values_list('anio', flat=True).distinct().order_by('anio')

    context = {
        'crimenes':    crimenes_paginados,
        'distritos':   distritos,
        'anios':       anios,
        'query':       query,
        'distrito_id': distrito_id,
        'anio':        anio,
        'arrest':      arrest,
    }
    return render(request, 'crimes/lista_crimenes.html', context)


def detalle_crimen(request, reporte_id):
    crimen = get_object_or_404(
        ReporteCrimen.objects.select_related(
            'iucr', 'iucr__fbi_code', 'distrito',
            'community_area', 'ubicacion_tipo', 'direccion'
        ),
        reporte_id=reporte_id
    )
    try:
        sospechoso = Sospechoso.objects.get(reporte_id=reporte_id)
    except Sospechoso.DoesNotExist:
        sospechoso = None

    return render(request, 'crimes/detalle_crimen.html', {
        'crimen':     crimen,
        'sospechoso': sospechoso,
    })


def crear_crimen(request):
    tipos     = TipoDelito.objects.all().order_by('primary_type')
    distritos = DistritoPolicial.objects.all().order_by('nombre_distrito')
    areas     = AreaComunitaria.objects.all().order_by('nombre_area')
    ubicaciones = UbicacionTipo.objects.all().order_by('descripcion')

    if request.method == 'POST':
        try:
            # Dirección
            direccion = DireccionGeografica.objects.create(
                block=request.POST.get('block', ''),
                latitude=request.POST.get('latitude') or None,
                longitude=request.POST.get('longitude') or None,
                community_area_id=request.POST.get('community_area_id') or None,
            )

            # Reporte
            import uuid
            crimen = ReporteCrimen.objects.create(
                id_original  = str(uuid.uuid4())[:20],
                case_number  = request.POST.get('case_number'),
                fecha_hora   = request.POST.get('fecha_hora'),
                iucr_id      = request.POST.get('iucr'),
                ubicacion_tipo_id = request.POST.get('ubicacion_tipo_id'),
                arrest       = request.POST.get('arrest') == 'on',
                domestic     = request.POST.get('domestic') == 'on',
                distrito_id  = request.POST.get('distrito_id') or None,
                ward         = request.POST.get('ward') or None,
                community_area_id = request.POST.get('community_area_id') or None,
                direccion_id = direccion.direccion_id,
                anio         = request.POST.get('anio'),
                estado_caso  = request.POST.get('estado_caso', 'ABIERTO'),
                nivel_prioridad = request.POST.get('nivel_prioridad', 3),
            )

            # Sospechoso
            Sospechoso.objects.create(
                reporte_id        = crimen.reporte_id,
                nombres           = request.POST.get('sosp_nombres', 'Desconocido'),
                apellidos         = request.POST.get('sosp_apellidos', 'Desconocido'),
                edad              = request.POST.get('sosp_edad') or None,
                genero            = request.POST.get('sosp_genero', ''),
                raza              = request.POST.get('sosp_raza', ''),
                estatura_cm       = request.POST.get('sosp_estatura') or None,
                estado_civil      = request.POST.get('sosp_estado_civil', ''),
                nacionalidad      = request.POST.get('sosp_nacionalidad', 'Estadounidense'),
                antecedentes      = request.POST.get('sosp_antecedentes') == 'on',
                estado_sospechoso = request.POST.get('sosp_estado', 'INVESTIGADO'),
            )

            messages.success(request, f'Crimen {crimen.case_number} registrado exitosamente.')
            return redirect('detalle_crimen', reporte_id=crimen.reporte_id)

        except Exception as e:
            messages.error(request, f'Error al registrar: {str(e)}')

    context = {
        'tipos':      tipos,
        'distritos':  distritos,
        'areas':      areas,
        'ubicaciones':ubicaciones,
        'accion':     'Registrar Nuevo Crimen',
    }
    return render(request, 'crimes/form_crimen.html', context)


def editar_crimen(request, reporte_id):
    crimen = get_object_or_404(ReporteCrimen, reporte_id=reporte_id)
    try:
        sospechoso = Sospechoso.objects.get(reporte_id=reporte_id)
    except Sospechoso.DoesNotExist:
        sospechoso = None

    tipos       = TipoDelito.objects.all().order_by('primary_type')
    distritos   = DistritoPolicial.objects.all().order_by('nombre_distrito')
    areas       = AreaComunitaria.objects.all().order_by('nombre_area')
    ubicaciones = UbicacionTipo.objects.all().order_by('descripcion')

    if request.method == 'POST':
        try:
            # Actualizar crimen
            crimen.case_number      = request.POST.get('case_number')
            crimen.fecha_hora       = request.POST.get('fecha_hora')
            crimen.iucr_id          = request.POST.get('iucr')
            crimen.ubicacion_tipo_id = request.POST.get('ubicacion_tipo_id')
            crimen.arrest           = request.POST.get('arrest') == 'on'
            crimen.domestic         = request.POST.get('domestic') == 'on'
            crimen.distrito_id      = request.POST.get('distrito_id') or None
            crimen.ward             = request.POST.get('ward') or None
            crimen.community_area_id = request.POST.get('community_area_id') or None
            crimen.anio             = request.POST.get('anio')
            crimen.estado_caso      = request.POST.get('estado_caso')
            crimen.nivel_prioridad  = request.POST.get('nivel_prioridad')
            crimen.save()

            # Actualizar sospechoso
            if sospechoso:
                sospechoso.nombres           = request.POST.get('sosp_nombres')
                sospechoso.apellidos         = request.POST.get('sosp_apellidos')
                sospechoso.edad              = request.POST.get('sosp_edad') or None
                sospechoso.genero            = request.POST.get('sosp_genero')
                sospechoso.raza              = request.POST.get('sosp_raza')
                sospechoso.estatura_cm       = request.POST.get('sosp_estatura') or None
                sospechoso.estado_civil      = request.POST.get('sosp_estado_civil')
                sospechoso.nacionalidad      = request.POST.get('sosp_nacionalidad')
                sospechoso.antecedentes      = request.POST.get('sosp_antecedentes') == 'on'
                sospechoso.estado_sospechoso = request.POST.get('sosp_estado')
                sospechoso.save()

            messages.success(request, f'Caso {crimen.case_number} actualizado correctamente.')
            return redirect('detalle_crimen', reporte_id=crimen.reporte_id)

        except Exception as e:
            messages.error(request, f'Error al actualizar: {str(e)}')

    context = {
        'crimen':      crimen,
        'sospechoso':  sospechoso,
        'tipos':       tipos,
        'distritos':   distritos,
        'areas':       areas,
        'ubicaciones': ubicaciones,
        'accion':      'Editar Crimen',
    }
    return render(request, 'crimes/form_crimen.html', context)


def eliminar_crimen(request, reporte_id):
    crimen = get_object_or_404(ReporteCrimen, reporte_id=reporte_id)

    if request.method == 'POST':
        case_number = crimen.case_number
        try:
            # Eliminar sospechoso primero (FK)
            Sospechoso.objects.filter(reporte_id=reporte_id).delete()
            # Eliminar dirección
            if crimen.direccion_id:
                DireccionGeografica.objects.filter(
                    direccion_id=crimen.direccion_id
                ).delete()
            # Eliminar crimen
            crimen.delete()
            messages.success(request, f'Caso {case_number} eliminado correctamente.')
            return redirect('lista_crimenes')
        except Exception as e:
            messages.error(request, f'Error al eliminar: {str(e)}')
            return redirect('detalle_crimen', reporte_id=reporte_id)

    return render(request, 'crimes/confirmar_eliminar.html', {'crimen': crimen})


def lista_distritos(request):
    distritos = DistritoPolicial.objects.all().order_by('distrito_id')
    for d in distritos:
        d.total_casos = ReporteCrimen.objects.filter(
            distrito_id=d.distrito_id
        ).count()
    return render(request, 'crimes/distritos.html', {'distritos': distritos})


def lista_areas(request):
    areas = AreaComunitaria.objects.select_related(
        'distrito'
    ).order_by('-indice_vulnerab')
    for area in areas:
        area.total_casos = ReporteCrimen.objects.filter(
            community_area_id=area.community_area_id
        ).count()
    return render(request, 'crimes/areas.html', {'areas': areas})