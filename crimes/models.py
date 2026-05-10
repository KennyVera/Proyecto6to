from django.db import models

class FbiClasificacion(models.Model):
    fbi_code = models.CharField(max_length=10, primary_key=True)
    nombre_crimen = models.CharField(max_length=100)
    descripcion = models.TextField(null=True, blank=True)
    nivel_gravedad = models.SmallIntegerField()
    categoria = models.CharField(max_length=50)
    aplica_fed = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)

    class Meta:
        managed = False  # Django no toca la tabla, ya existe
        db_table = 'fbi_clasificacion'

    def __str__(self):
        return f"{self.fbi_code} - {self.nombre_crimen}"


class TipoDelito(models.Model):
    iucr = models.CharField(max_length=10, primary_key=True)
    primary_type = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)
    fbi_code = models.ForeignKey(
        FbiClasificacion, on_delete=models.SET_NULL,
        null=True, db_column='fbi_code'
    )
    subcategoria = models.CharField(max_length=80, null=True, blank=True)
    requiere_peritos = models.BooleanField(default=False)
    tiempo_resp_minutos = models.SmallIntegerField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'tipo_delito'

    def __str__(self):
        return f"{self.iucr} - {self.primary_type}"


class DistritoPolicial(models.Model):
    distrito_id = models.SmallIntegerField(primary_key=True)
    nombre_distrito = models.CharField(max_length=100)
    jefe_distrito = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)
    zona_ciudad = models.CharField(max_length=50)
    efectivos_asig = models.SmallIntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'distrito_policial'

    def __str__(self):
        return self.nombre_distrito


class AreaComunitaria(models.Model):
    community_area_id = models.SmallIntegerField(primary_key=True)
    nombre_area = models.CharField(max_length=100)
    distrito = models.ForeignKey(
        DistritoPolicial, on_delete=models.SET_NULL,
        null=True, db_column='distrito_id'
    )
    zona_ciudad = models.CharField(max_length=50)
    poblacion_est = models.IntegerField(default=0)
    ingreso_medio_anual = models.DecimalField(
        max_digits=10, decimal_places=2, null=True
    )
    indice_vulnerab = models.SmallIntegerField(default=3)
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'area_comunitaria'

    def __str__(self):
        return self.nombre_area


class UbicacionTipo(models.Model):
    ubicacion_tipo_id = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=150, unique=True)
    clasificacion_riesgo = models.CharField(max_length=30, default='MEDIO')
    interior_exterior = models.CharField(max_length=15, default='EXTERIOR')
    requiere_vigilancia = models.BooleanField(default=False)

    class Meta:
        managed = False
        db_table = 'ubicacion_tipo'

    def __str__(self):
        return self.descripcion


class DireccionGeografica(models.Model):
    direccion_id = models.AutoField(primary_key=True)
    block = models.CharField(max_length=100, null=True, blank=True)
    x_coordinate = models.DecimalField(
        max_digits=14, decimal_places=6, null=True
    )
    y_coordinate = models.DecimalField(
        max_digits=14, decimal_places=6, null=True
    )
    latitude = models.DecimalField(
        max_digits=12, decimal_places=8, null=True
    )
    longitude = models.DecimalField(
        max_digits=12, decimal_places=8, null=True
    )
    location = models.CharField(max_length=100, null=True, blank=True)
    community_area = models.ForeignKey(
        AreaComunitaria, on_delete=models.SET_NULL,
        null=True, db_column='community_area_id'
    )

    class Meta:
        managed = False
        db_table = 'direccion_geografica'

    def __str__(self):
        return self.block or 'Sin dirección'


class ReporteCrimen(models.Model):
    reporte_id = models.AutoField(primary_key=True)
    id_original = models.CharField(max_length=20, unique=True)
    case_number = models.CharField(max_length=20, unique=True)
    fecha_hora = models.DateTimeField()
    iucr = models.ForeignKey(
        TipoDelito, on_delete=models.SET_NULL,
        null=True, db_column='iucr'
    )
    ubicacion_tipo = models.ForeignKey(
        UbicacionTipo, on_delete=models.SET_NULL,
        null=True, db_column='ubicacion_tipo_id'
    )
    arrest = models.BooleanField(default=False)
    domestic = models.BooleanField(default=False)
    distrito = models.ForeignKey(
        DistritoPolicial, on_delete=models.SET_NULL,
        null=True, db_column='distrito_id'
    )
    ward = models.SmallIntegerField(null=True, blank=True)
    community_area = models.ForeignKey(
        AreaComunitaria, on_delete=models.SET_NULL,
        null=True, db_column='community_area_id'
    )
    direccion = models.ForeignKey(
        DireccionGeografica, on_delete=models.SET_NULL,
        null=True, db_column='direccion_id'
    )
    anio = models.SmallIntegerField()
    estado_caso = models.CharField(max_length=30, default='ABIERTO')
    nivel_prioridad = models.SmallIntegerField(default=3)

    class Meta:
        managed = False
        db_table = 'reporte_crimen'

    def __str__(self):
        return f"{self.case_number} - {self.estado_caso}"




class Sospechoso(models.Model):
    sospechoso_id     = models.AutoField(primary_key=True)
    reporte           = models.OneToOneField(
        ReporteCrimen, on_delete=models.CASCADE,
        db_column='reporte_id', related_name='sospechoso'
    )
    nombres           = models.CharField(max_length=100)
    apellidos         = models.CharField(max_length=100)
    edad              = models.SmallIntegerField(null=True, blank=True)
    genero            = models.CharField(max_length=20, null=True, blank=True)
    raza              = models.CharField(max_length=50, null=True, blank=True)
    estatura_cm       = models.SmallIntegerField(null=True, blank=True)
    estado_civil      = models.CharField(max_length=30, null=True, blank=True)
    nacionalidad      = models.CharField(max_length=60, default='Estadounidense')
    antecedentes      = models.BooleanField(default=False)
    estado_sospechoso = models.CharField(max_length=30, default='INVESTIGADO')

    class Meta:
        managed = False
        db_table = 'sospechoso'

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"