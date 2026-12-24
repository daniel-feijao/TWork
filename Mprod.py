class Product:
    """
    Permite cadastrar um produto que recebe:
    name-> nome do produto (str)
    description-> descrição do produto (str)
    price-> valor do produto (float)
    typ-> categoria do produto (str)
    NCM-> Nomenclatura Comum do Mercosul do produto (str)

    """

    def __init__(self, name, description, price, typ, NCM):
        self.name = name
        self.description = description
        self.price = price
        self.typ = typ
        self.NCM = NCM

    def __str__(self):
        id = self.name
        return id

    def upd_name(self, name):
        self.name = name

    def upd_description(self, description):
        self.description = description

    def upd_price(self, price):
        self.price = price

