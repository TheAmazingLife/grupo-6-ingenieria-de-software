workspace "Sistema de Incidentes Escolares" "Modelo C4 exportado desde Modelo_C4.drawio — Contexto, Contenedores y Componentes del backend." {

    model {
        funcionario = person "Funcionario" "Personal del establecimiento que registra incidentes de convivencia y adjunta evidencia cuando corresponde."
        encargado = person "Encargado de Convivencia" "Funcionario que gestiona casos de convivencia, supervisa incidentes, actualiza su estado y registra acciones de seguimiento."

        sistemaIncidentes = softwareSystem "Sistema de Incidentes Escolares" "Sistema para registrar y gestionar incidentes de convivencia escolar y su seguimiento." {
            web = container "Aplicación Web (UI)" "Interfaz utilizada por los funcionarios para registrar, consultar y gestionar incidentes." "React"
            estatico = container "Servidor de Contenido Estático" "Distribuye archivos estáticos de la interfaz de usuario (HTML, CSS, JavaScript)." ""
            backend = container "Backend" "Gestiona incidentes, casos, evidencias y seguimiento, integrándose con datos de estudiantes y notificaciones." "Node.js + Express" {
                ctrlIncidentes = component "Controlador de Incidentes (API)" "Expone endpoints para registrar, modificar y consultar incidentes de convivencia." "Node.js + Express"
                ctrlEstudiantes = component "Controlador de Estudiantes (API)" "Expone endpoints para consultar información de estudiantes y su historial de incidentes." "Node.js + Express"
                ctrlReportes = component "Controlador de Reportes (API)" "Expone endpoints para la generación de datos de visualización y análisis." "Node.js + Express"
                ctrlCasos = component "Controlador de Casos (API)" "Expone endpoints para registrar, consultar y gestionar casos." "Node.js + Express"
                svcIncidentes = component "Servicio de Gestión de Incidentes" "Gestiona el registro, modificación y consulta de incidentes, incluyendo involucrados, evidencias y acciones de seguimiento." "Node.js"
                svcEstudiantes = component "Servicio de Estudiantes" "Gestiona información de estudiantes y su historial." "Node.js"
                svcReportes = component "Servicio de Reportes" "Procesa información de incidentes para generar datos agregados y visualizaciones." "Node.js"
                svcCasos = component "Servicio de Gestión de Casos" "Gestiona la agrupación de incidentes en casos y la actualización de su estado." "Node.js"
                svcEvidencias = component "Servicio de Evidencias" "Gestiona el almacenamiento y recuperación de archivos asociados a incidentes." "Node.js"
                svcNotificaciones = component "Servicio de Notificaciones" "Gestiona el envío de notificaciones por correo electrónico." "Node.js"
                repositorio = component "Repositorio" "Gestiona el acceso y persistencia de datos en la base de datos." "Node.js + ORM (Prisma)"
            }
            baseDatos = container "Base de Datos del Sistema" "Almacena datos de incidentes, usuarios, estudiantes y seguimiento de casos." "PostgreSQL Database"
            bucketEvidencias = container "Bucket de Evidencias" "Almacena archivos asociados a los incidentes, como imágenes o documentos de evidencia." "Supabase Storage"
        }

        correo = softwareSystem "Sistema de Correo Electrónico" "Servicio externo para envío de notificaciones."
        fuenteInstitucional = softwareSystem "Fuente de Datos Institucional" "Base de datos externa del establecimiento utilizada para obtener información de estudiantes y validar credenciales de acceso."

        // Nivel 1: contexto del sistema
        funcionario -> sistemaIncidentes "Registra incidentes de convivencia y evidencias."
        encargado -> sistemaIncidentes "Gestiona casos, estados y acciones de seguimiento."
        sistemaIncidentes -> correo "Envía solicitudes de testificación a funcionarios."
        correo -> funcionario "Entrega solicitudes de testificación."
        sistemaIncidentes -> fuenteInstitucional "Consulta información de estudiantes y valida credenciales de acceso."

        // Nivel 2: contenedores
        encargado -> web "Interactúa con el sistema"
        funcionario -> web "Interactúa con el sistema"
        funcionario -> estatico "Carga la interfaz (activos estáticos)"
        estatico -> web "Entrega contenido a la aplicación cliente"

        web -> backend "Envía solicitudes para registrar incidentes, consultar información y gestionar casos."
        backend -> baseDatos "Almacena y consulta información de incidentes, casos y seguimiento."
        backend -> bucketEvidencias "Guarda y recupera evidencias (archivos multimedia)"
        backend -> correo "Envía notificaciones"
        backend -> fuenteInstitucional "Consulta información de estudiantes y valida credenciales"

        // Correo entrega correos al funcionario (vista contenedores)
        correo -> funcionario "Entrega correos con solicitudes de testificación"

        // Nivel 3: componentes dentro del Backend
        web -> ctrlIncidentes "Envía solicitudes para registrar, consultar y gestionar incidentes."
        web -> ctrlEstudiantes "Solicita información de estudiantes y su historial de incidentes."
        web -> ctrlReportes "Solicita datos para visualización y generación de reportes."
        web -> ctrlCasos "Envía solicitudes para registrar, consultar y gestionar casos."

        ctrlIncidentes -> svcIncidentes "Envía solicitudes para registrar y gestionar incidentes."
        ctrlEstudiantes -> svcEstudiantes "Solicita información de estudiantes."
        ctrlReportes -> svcReportes "Solicita datos para visualización."
        ctrlCasos -> svcCasos "Envía solicitudes para registrar y gestionar casos."

        svcIncidentes -> repositorio "Gestiona la persistencia de incidentes."
        svcCasos -> repositorio "Maneja la persistencia de los casos."
        svcReportes -> repositorio "Consulta datos para generar gráficos."
        svcEstudiantes -> repositorio "Consulta incidentes de estudiantes."

        repositorio -> baseDatos "Consulta y almacena datos del sistema"

        svcEvidencias -> bucketEvidencias "Almacena y recupera archivos"
        svcNotificaciones -> correo "Envía notificaciones."

        svcIncidentes -> svcNotificaciones "Solicita envío de notificaciones."
        svcIncidentes -> svcEvidencias "Gestiona archivos multimedia asociados a incidentes."
        svcCasos -> svcIncidentes "Consulta incidentes para agruparlos en casos."

        svcEstudiantes -> fuenteInstitucional "Obtiene información de estudiantes."
        svcReportes -> svcEstudiantes "Consulta información de curso/alumno."
    }

    views {
        systemContext sistemaIncidentes "SystemContext" {
            include *
            autolayout lr
        }

        container sistemaIncidentes "Containers" {
            include *
            autolayout tb
        }

        component backend "Components" {
            include *
            autolayout tb
        }

        theme default
    }
}
