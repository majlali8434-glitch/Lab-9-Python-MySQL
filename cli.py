import click
from models import Session, Cours

@click.group()
def cli():
    """CLI de gestion de la base universite."""
    pass

@cli.command("add-course")
@click.argument("titre")
@click.option("--credits", default=3, help="Nombre de crédits du cours.")
def add_course(titre, credits):
    """Ajouter un nouveau cours."""
    session = Session()
    try:
        cours = Cours(titre=titre, credits=credits)
        session.add(cours)
        session.commit()
        click.echo(f"Cours ajouté : {cours.id} - {cours.titre} ({cours.credits} crédits)")
    except Exception as e:
        session.rollback()
        click.echo(f"Erreur : {e}")
    finally:
        session.close()

@cli.command("list-courses")
def list_courses():
    """Lister tous les cours."""
    session = Session()
    try:
        cours_list = session.query(Cours).all()
        if not cours_list:
            click.echo("Aucun cours trouvé.")
            return
        for c in cours_list:
            click.echo(f"[{c.id}] {c.titre} - {c.credits} crédits")
    finally:
        session.close()

@cli.command("update-course")
@click.argument("course_id", type=int)
@click.option("--titre", default=None, help="Nouveau titre.")
@click.option("--credits", default=None, type=int, help="Nouveau nombre de crédits.")
def update_course(course_id, titre, credits):
    """Modifier un cours existant."""
    session = Session()
    try:
        cours = session.query(Cours).filter_by(id=course_id).first()
        if not cours:
            click.echo(f"Cours {course_id} introuvable.")
            return
        if titre is not None:
            cours.titre = titre
        if credits is not None:
            cours.credits = credits
        session.commit()
        click.echo(f"Cours mis à jour : [{cours.id}] {cours.titre} ({cours.credits} crédits)")
    except Exception as e:
        session.rollback()
        click.echo(f"Erreur : {e}")
    finally:
        session.close()

@cli.command("delete-course")
@click.argument("course_id", type=int)
def delete_course(course_id):
    """Supprimer un cours par son ID."""
    session = Session()
    try:
        cours = session.query(Cours).filter_by(id=course_id).first()
        if not cours:
            click.echo(f"Cours {course_id} introuvable.")
            return
        session.delete(cours)
        session.commit()
        click.echo(f"Cours {course_id} supprimé avec succès.")
    except Exception as e:
        session.rollback()
        click.echo(f"Erreur : {e}")
    finally:
        session.close()

if __name__ == "__main__":
    cli()