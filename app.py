from flask import Flask, request, redirect, render_template, url_for, flash
import sqlite3

app = Flask(__name__)  
app.secret_key = 'Unaclavesecreta'

# Función para conectar a la base de datos
def get_db_connection():
    conn = sqlite3.connect("instituto.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    return redirect(url_for('estudiantes'))


@app.route("/estudiantes") 
def estudiantes():
    conn = get_db_connection()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return render_template('estudiantes.html', estudiantes=estudiantes)


@app.route("/estudiante/nuevo", methods=['GET', 'POST'])
def nuevo_estudiante():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        fecha_nacimiento = request.form['fecha_nacimiento']

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento) VALUES (?, ?, ?)",
            (nombre, apellido, fecha_nacimiento)
        )
        conn.commit()
        conn.close()

        flash('Estudiante agregado correctamente', 'success')
        return redirect(url_for('estudiantes'))

    return render_template('form_estudiante.html')

@app.route("/estudiante/eliminar/<int:id>")
def eliminar_estudiante(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM estudiantes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash("Estudiante eliminado correctamente", "success")
    return redirect(url_for('estudiantes'))
@app.route("/estudiante/editar/<int:id>", methods=['GET', 'POST'])
def editar_estudiante(id):
    conn = get_db_connection()
    estudiante = conn.execute("SELECT * FROM estudiantes WHERE id = ?", (id,)).fetchone()

    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        fecha_nacimiento = request.form['fecha_nacimiento']

        conn.execute("""
            UPDATE estudiantes
            SET nombre = ?, apellido = ?, fecha_nacimiento = ?
            WHERE id = ?
        """, (nombre, apellido, fecha_nacimiento, id))
        conn.commit()
        conn.close()
        flash("Estudiante actualizado correctamente", "success")
        return redirect(url_for('estudiantes'))

    conn.close()
    return render_template("form_estudiante.html", estudiante=estudiante)


@app.route("/cursos") 
def cursos():
    conn = get_db_connection()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    conn.close()
    return render_template('cursos.html', cursos=cursos)


  
@app.route("/curso/nuevo", methods=['GET', 'POST'])
def nuevo_curso():
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']

        conn = get_db_connection()
        conn.execute("INSERT INTO cursos (descripcion, horas) VALUES (?, ?)", (descripcion, horas))
        conn.commit()
        conn.close()

        flash('Curso agregado correctamente', 'success')
        return redirect(url_for('cursos'))

    return render_template('form_curso.html')


@app.route('/curso/eliminar/<int:id>')
def eliminar_curso(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM cursos WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Curso eliminado correctamente', 'success')
    return redirect(url_for('cursos'))

@app.route('/curso/editar/<int:id>', methods=['GET', 'POST'])
def editar_curso(id):
    conn = get_db_connection()
    curso = conn.execute('SELECT * FROM cursos WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']
        conn.execute(
            'UPDATE cursos SET descripcion=?, horas=? WHERE id=?',
            (descripcion, horas, id)
        )
        conn.commit()
        conn.close()
        flash('Curso actualizado correctamente', 'success')
        return redirect(url_for('cursos'))
    conn.close()
    return render_template('form_curso.html', curso=curso)

@app.route("/inscripciones") 
def inscripciones():
    conn = get_db_connection()
    inscripciones = conn.execute("""
        SELECT i.id, i.fecha,
       e.nombre || ' ' || e.apellido AS estudiante,
       c.descripcion AS curso
        FROM inscripciones i
        JOIN estudiantes e ON i.estudiante_id = e.id
        JOIN cursos c ON i.curso_id = c.id

    """).fetchall()
    conn.close()
    return render_template('inscripciones.html', inscripciones=inscripciones)    


@app.route("/inscripcion/nueva", methods=['GET', 'POST'])
def nueva_inscripcion():
    conn = get_db_connection()
    estudiantes = conn.execute("SELECT * FROM estudiantes").fetchall()
    cursos = conn.execute("SELECT * FROM cursos").fetchall()

    if request.method == 'POST':
        estudiante_id = request.form['estudiante_id']
        curso_id = request.form['curso_id']
        fecha = request.form['fecha']

        conn.execute(
            "INSERT INTO inscripciones (estudiante_id, curso_id, fecha) VALUES (?, ?, ?)",
            (estudiante_id, curso_id, fecha)
        )
        conn.commit()
        conn.close()

        flash("Inscripción agregada correctamente", "success")
        return redirect(url_for('inscripciones'))

    conn.close()
    return render_template('form_inscripcion.html', estudiantes=estudiantes, cursos=cursos)



@app.route('/inscripcion/eliminar/<int:id>')
def eliminar_inscripcion(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM inscripciones WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Inscripción eliminada correctamente', 'success')
    return redirect(url_for('inscripciones'))

    
if __name__ == "__main__":
    app.run(debug=True)
