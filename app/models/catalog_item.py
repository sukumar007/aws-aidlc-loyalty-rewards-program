from app.extensions import db


class CatalogItem(db.Model):
    __tablename__ = 'catalog_items'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    points_cost = db.Column(db.Integer, nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    redemptions = db.relationship('Redemption', backref='catalog_item', lazy='dynamic')

    def __repr__(self):
        return f'<CatalogItem {self.name}>'
