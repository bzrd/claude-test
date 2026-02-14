import type { Wallet, PriceData } from '../types';

interface Props {
  wallets: Wallet[];
  prices: PriceData;
  loading: boolean;
  onRefresh: () => void;
}

export function PortfolioSummary({ wallets, prices, loading, onRefresh }: Props) {
  const allAssets = wallets.flatMap((w) => w.assets);
  const totalValue = allAssets.reduce((sum, asset) => {
    const price = prices[asset.id]?.usd ?? 0;
    return sum + asset.amount * price;
  }, 0);

  const assetCount = new Set(allAssets.map((a) => a.id)).size;

  return (
    <div className="portfolio-summary">
      <div className="summary-main">
        <span className="summary-label">Gesamtwert</span>
        <span className="summary-value">
          ${totalValue.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
        </span>
      </div>
      <div className="summary-details">
        <div className="summary-stat">
          <span className="stat-value">{wallets.length}</span>
          <span className="stat-label">{wallets.length === 1 ? 'Wallet' : 'Wallets'}</span>
        </div>
        <div className="summary-stat">
          <span className="stat-value">{assetCount}</span>
          <span className="stat-label">Assets</span>
        </div>
        <button className="btn-refresh" onClick={onRefresh} disabled={loading}>
          {loading ? 'Laden...' : 'Aktualisieren'}
        </button>
      </div>
    </div>
  );
}
