from ariadne import QueryType, make_executable_schema

query = QueryType()

# Моковые данные
RATES = {
    "USD/RUB": 90.50,
    "EUR/RUB": 98.20,
}

# Описание схемы на языке GraphQL (SDL)
type_defs = """
    type Rate {
        pair: String!
        value: Float!
    }

    type Query {
        rates: [Rate!]!
        rate(pair: String!): Rate
    }
"""

# Логика resolver'ов
@query.field("rates")
def resolve_rates(*_):
    return [{"pair": k, "value": v} for k, v in RATES.items()]

@query.field("rate")
def resolve_rate(*_, pair: str):
    if pair in RATES:
        return {"pair": pair, "value": RATES[pair]}
    return None

# Создаем схему
schema = make_executable_schema(type_defs, query)