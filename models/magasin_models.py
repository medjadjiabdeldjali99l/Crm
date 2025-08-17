# models/magasin_models.py
from sqlalchemy import Column, Integer, String, Text
from database import Base

class MagasinModel(Base):
    __tablename__ = "magasins"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(255), nullable=False)
    adresse = Column(Text, nullable=True)
    tel = Column(String(20), nullable=False)
    mdp_hashed = Column(Text, nullable=False)
