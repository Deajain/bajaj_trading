from storage.memory_store import portfolio_data

def get_portfolio():
    return list(portfolio_data.values())
