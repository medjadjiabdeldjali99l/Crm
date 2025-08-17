from sqlalchemy import Column, Integer, String, Text, ForeignKey
from database import Base
from models.magasin_models import MagasinModel

class UserModel(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    magasin_id = Column(Integer, ForeignKey("magasins.id", ondelete="CASCADE"))
    nom = Column(String(255), nullable=False)  # correspond à "nom"
    tel = Column(String(20), unique=True, nullable=False)  # correspond à "tel"
    mdp_hashed = Column(Text, nullable=False)  # correspond à "mdp_hashed"
    role = Column(String, nullable=False)  # correspond à role_type