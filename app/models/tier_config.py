import json
from app.extensions import db


class TierConfig(db.Model):
    __tablename__ = 'tier_configs'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), unique=True, nullable=False)
    min_spend = db.Column(db.Float, nullable=False)
    max_spend = db.Column(db.Float, nullable=True)
    sort_order = db.Column(db.Integer, nullable=False)
    benefits_json = db.Column(db.Text, nullable=False, default='[]')

    @property
    def benefits(self):
        return json.loads(self.benefits_json)

    @benefits.setter
    def benefits(self, value):
        self.benefits_json = json.dumps(value)

    def __repr__(self):
        return f'<TierConfig {self.name}>'
