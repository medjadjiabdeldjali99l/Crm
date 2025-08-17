# models/client_models.py
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from database import Base

class ClientModel(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    magasin_id = Column(Integer, ForeignKey("magasins.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    tel = Column(String(20), nullable=False)
    montant = Column(Numeric(10, 2), default=0)
    facebook = Column(String(255), nullable=True)
    instagram = Column(String(255), nullable=True)
    tiktok = Column(String(255), nullable=True)
