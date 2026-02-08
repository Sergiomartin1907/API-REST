let modalZapatilla;

document.addEventListener('DOMContentLoaded', function() {
    modalZapatilla = new bootstrap.Modal(document.getElementById('modalZapatilla'));
});

function abrirModalNuevo() {
    document.getElementById('modalZapatillaLabel').textContent = 'Nueva Zapatilla';
    document.getElementById('formZapatilla').reset();
    document.getElementById('zapatillaId').value = '';
    modalZapatilla.show();
}

async function abrirModalEditar(id) {
    document.getElementById('modalZapatillaLabel').textContent = 'Editar Zapatilla';
    document.getElementById('zapatillaId').value = id;

    try {
        const response = await fetch(`/api/zapatillas/${id}`);
        if (!response.ok) throw new Error('Error al cargar datos');
        
        const zapatilla = await response.json();
        
        document.getElementById('marca').value = zapatilla.marca;
        document.getElementById('modelo').value = zapatilla.modelo;
        document.getElementById('talla').value = zapatilla.talla;
        document.getElementById('color').value = zapatilla.color;
        document.getElementById('precio').value = zapatilla.precio;
        document.getElementById('stock').value = zapatilla.stock;

        modalZapatilla.show();
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function guardarZapatilla() {
    const id = document.getElementById('zapatillaId').value;
    const datos = {
        marca: document.getElementById('marca').value,
        modelo: document.getElementById('modelo').value,
        talla: document.getElementById('talla').value,
        color: document.getElementById('color').value,
        precio: parseFloat(document.getElementById('precio').value),
        stock: parseInt(document.getElementById('stock').value)
    };

    const url = id ? `/api/zapatillas/${id}` : '/api/zapatillas';
    const metodo = id ? 'PUT' : 'POST';

    try {
        const response = await fetch(url, {
            method: metodo,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(datos)
        });

        if (response.ok) {
            modalZapatilla.hide();
            location.reload();
        } else {
            alert('Error al guardar');
        }
    } catch (error) {
        console.error(error);
    }
}

async function eliminarZapatilla(id) {
    // 1. Confirmación del usuario
    if (!confirm('¿Estás seguro de que deseas eliminar esta zapatilla?')) {
        return;
    }
    
    try {
        // 2. Petición al servidor
        const response = await fetch(`/api/zapatillas/${id}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            // 3. Respuesta visual inmediata
            alert('Zapatilla eliminada correctamente');
            
            // Eliminamos la fila de la tabla sin recargar toda la página
            const fila = document.getElementById(`fila-${id}`);
            if (fila) {
                fila.remove();
            }
            
            // Actualizamos el contador que tienes al final de la tabla
            actualizarContador();
        } else {
            const errorData = await response.json();
            alert('Error al eliminar: ' + (errorData.detail || 'Error desconocido'));
        }
    } catch (error) {
        console.error('Error en la petición:', error);
        alert('No se pudo conectar con el servidor');
    }
}

// Función auxiliar para mantener el contador al día
function actualizarContador() {
    const tabla = document.getElementById('tablaZapatillas');
    const totalProductos = document.getElementById('totalProductos');
    if (tabla && totalProductos) {
        // Contamos cuántas filas quedan en el cuerpo de la tabla
        totalProductos.textContent = tabla.rows.length;
    }
}
