import { useState, useEffect, useCallback } from 'react';
import type { PriceData, Wallet } from '../types';
import { fetchPrices } from '../utils/api';

export function usePrices(wallets: Wallet[]) {
  const [prices, setPrices] = useState<PriceData>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const allCoinIds = Array.from(
    new Set(wallets.flatMap((w) => w.assets.map((a) => a.id)))
  );

  const refresh = useCallback(async () => {
    if (allCoinIds.length === 0) {
      setPrices({});
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const data = await fetchPrices(allCoinIds);
      setPrices(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch prices');
    } finally {
      setLoading(false);
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [allCoinIds.join(',')]);

  useEffect(() => {
    refresh();
    const interval = setInterval(refresh, 60_000);
    return () => clearInterval(interval);
  }, [refresh]);

  return { prices, loading, error, refresh };
}
