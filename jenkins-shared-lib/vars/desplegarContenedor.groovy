// Uso: desplegarContenedor(nombre: 'tareas-staging', imagen: 'registry:5000/tareas-api:14-a3f9c2d', puerto: 8081)
// Borra el contenedor anterior (si existe) y levanta el nuevo mapeando puerto -> 5000 interno.
def call(Map cfg = [:]) {
    ['nombre', 'imagen', 'puerto'].each { clave ->
        if (!cfg[clave]) {
            error "desplegarContenedor: falta el parámetro '${clave}'"
        }
    }
    sh """
        docker rm -f ${cfg.nombre} 2>/dev/null || true
        docker run -d --name ${cfg.nombre} --restart unless-stopped \\
            -p ${cfg.puerto}:5000 ${cfg.imagen}
    """
    echo "Contenedor ${cfg.nombre} desplegado con ${cfg.imagen} en el puerto ${cfg.puerto}"
}
