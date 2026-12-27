from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Date, Float
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from urllib.parse import quote_plus

password = quote_plus("mon mot de passe.")
engine = create_engine(f"mysql+pymysql://root:{password}@localhost/universite")
Session = sessionmaker(bind=engine)
Base = declarative_base()
class Etudiant(Base):
    __tablename__ = "ETUDIANT"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    inscriptions = relationship("Inscription", back_populates="etudiant")

class Professeur(Base):
    __tablename__ = "PROFESSEUR"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    specialite = Column(String(100))
    enseignements = relationship("Enseignement", back_populates="professeur")

class Cours(Base):
    __tablename__ = "COURS"
    id = Column(Integer, primary_key=True, autoincrement=True)
    titre = Column(String(150), nullable=False)
    credits = Column(Integer, default=3)
    enseignements = relationship("Enseignement", back_populates="cours")
    inscriptions = relationship("Inscription", back_populates="cours")

class Enseignement(Base):
    __tablename__ = "ENSEIGNEMENT"
    id = Column(Integer, primary_key=True, autoincrement=True)
    professeur_id = Column(Integer, ForeignKey("PROFESSEUR.id"), nullable=False)
    cours_id = Column(Integer, ForeignKey("COURS.id"), nullable=False)
    annee = Column(Integer)
    professeur = relationship("Professeur", back_populates="enseignements")
    cours = relationship("Cours", back_populates="enseignements")

class Inscription(Base):
    __tablename__ = "INSCRIPTION"
    id = Column(Integer, primary_key=True, autoincrement=True)
    etudiant_id = Column(Integer, ForeignKey("ETUDIANT.id"), nullable=False)
    cours_id = Column(Integer, ForeignKey("COURS.id"), nullable=False)
    date_inscription = Column(Date)
    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")
    examens = relationship("Examen", back_populates="inscription")

class Examen(Base):
    __tablename__ = "EXAMEN"
    id = Column(Integer, primary_key=True, autoincrement=True)
    inscription_id = Column(Integer, ForeignKey("INSCRIPTION.id"), nullable=False)
    date_examen = Column(Date)
    note = Column(Float)
    inscription = relationship("Inscription", back_populates="examens")

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("Tables créées avec succès dans universite !")
