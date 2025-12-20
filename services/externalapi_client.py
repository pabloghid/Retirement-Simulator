import requests

YAHOO_API_URL = "https://query1.finance.yahoo.com/v8/finance/chart/"

HEADER = {
    "Accept": "application/json",
    "Cookie": "A3=d=AQABBDtiMWUCEN37kA8Fft6PSSwPDqaRp_UFEgEBCAH4K2daZx4Ab2UB_eMDAAcIO2IxZaaRp_U&S=AQAAApmNFA7lFp1ixgVkopbLAHs; A1=d=AQABBDtiMWUCEN37kA8Fft6PSSwPDqaRp_UFEgEBCAH4K2daZx4Ab2UB_eMDAAcIO2IxZaaRp_U&S=AQAAApmNFA7lFp1ixgVkopbLAHs; A1S=d=AQABBDtiMWUCEN37kA8Fft6PSSwPDqaRp_UFEgEBCAH4K2daZx4Ab2UB_eMDAAcIO2IxZaaRp_U&S=AQAAApmNFA7lFp1ixgVkopbLAHs",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
}

async def get_ibov_annual_return():
    """Obtém o retorno anual do índice IBOVESPA.
    """
    try:
        data = await fetch_bvsp()
        # Calculo CAGR
        annual_return = calculate_annual_return(data)

        return annual_return

    except Exception as e:
        print(f"Erro ao buscar retorno anual do IBOV: {e}")
        return None

async def get_selic_annual():
    data = await fetch_selic()
    last = data[-1]['valor']
    percentage = float(last) / 100
    print(percentage)
    return percentage


async def fetch_bvsp():
    url = (
        "https://query1.finance.yahoo.com/v8/finance/chart/%5EBVSP?range=5y&interval=1mo"
    )
    r = requests.get(url, headers=HEADER)
    r.raise_for_status()
    
    result = r.json()["chart"]["result"][0]
    closes = result["indicators"]["quote"][0]["close"]
    
    return closes

def calculate_annual_return(closes):
    if closes[0] <= 0:
        raise ValueError("Valor inicial inválido")

    years = 5

    return (closes[-1] / closes[0]) ** (1 / years) - 1


async def fetch_selic():
    url = (
        "https://api.bcb.gov.br/dados/serie/bcdata.sgs.4189/dados?formato=json"
    )
    r = requests.get(url)
    r.raise_for_status()

    return r.json()