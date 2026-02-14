import { useState, useEffect, useRef } from 'react';
import { searchCoins } from '../utils/api';
import type { CoinSearchResult } from '../utils/api';

interface Props {
  walletId: string;
  onAdd: (walletId: string, asset: { id: string; symbol: string; name: string; amount: number }) => void;
  onCancel: () => void;
}

export function AddAssetForm({ walletId, onAdd, onCancel }: Props) {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState<CoinSearchResult[]>([]);
  const [selected, setSelected] = useState<CoinSearchResult | null>(null);
  const [amount, setAmount] = useState('');
  const [searching, setSearching] = useState(false);
  const debounceRef = useRef<ReturnType<typeof setTimeout>>();

  useEffect(() => {
    if (!query.trim() || selected) {
      setResults([]);
      return;
    }
    clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(async () => {
      setSearching(true);
      try {
        const coins = await searchCoins(query);
        setResults(coins);
      } catch {
        setResults([]);
      } finally {
        setSearching(false);
      }
    }, 400);
    return () => clearTimeout(debounceRef.current);
  }, [query, selected]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!selected || !amount || parseFloat(amount) <= 0) return;
    onAdd(walletId, {
      id: selected.id,
      symbol: selected.symbol.toUpperCase(),
      name: selected.name,
      amount: parseFloat(amount),
    });
  };

  return (
    <form className="add-asset-form" onSubmit={handleSubmit}>
      <div className="form-group">
        <label>Kryptowaehrung</label>
        {selected ? (
          <div className="selected-coin">
            <span>{selected.name} ({selected.symbol.toUpperCase()})</span>
            <button type="button" className="btn-icon" onClick={() => { setSelected(null); setQuery(''); }}>
              x
            </button>
          </div>
        ) : (
          <>
            <input
              type="text"
              placeholder="Suche z.B. Bitcoin, Ethereum..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              autoFocus
            />
            {searching && <div className="search-status">Suche...</div>}
            {results.length > 0 && (
              <ul className="search-results">
                {results.map((coin) => (
                  <li key={coin.id} onClick={() => { setSelected(coin); setQuery(coin.name); }}>
                    <span className="coin-name">{coin.name}</span>
                    <span className="coin-symbol">{coin.symbol.toUpperCase()}</span>
                  </li>
                ))}
              </ul>
            )}
          </>
        )}
      </div>
      {selected && (
        <div className="form-group">
          <label>Menge</label>
          <input
            type="number"
            step="any"
            min="0"
            placeholder="0.00"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            autoFocus
          />
        </div>
      )}
      <div className="form-actions">
        <button type="submit" className="btn-primary" disabled={!selected || !amount}>
          Asset hinzufuegen
        </button>
        <button type="button" className="btn-secondary" onClick={onCancel}>
          Abbrechen
        </button>
      </div>
    </form>
  );
}
