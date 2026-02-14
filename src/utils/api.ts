import type { PriceData } from '../types';

const COINGECKO_API = 'https://api.coingecko.com/api/v3';

export async function fetchPrices(coinIds: string[]): Promise<PriceData> {
  if (coinIds.length === 0) return {};
  const ids = coinIds.join(',');
  const res = await fetch(
    `${COINGECKO_API}/simple/price?ids=${ids}&vs_currencies=usd&include_24hr_change=true`
  );
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json();
}

export interface CoinSearchResult {
  id: string;
  symbol: string;
  name: string;
}

export async function searchCoins(query: string): Promise<CoinSearchResult[]> {
  if (!query.trim()) return [];
  const res = await fetch(`${COINGECKO_API}/search?query=${encodeURIComponent(query)}`);
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  const data = await res.json();
  return data.coins.slice(0, 10).map((c: { id: string; symbol: string; name: string }) => ({
    id: c.id,
    symbol: c.symbol,
    name: c.name,
  }));
}
