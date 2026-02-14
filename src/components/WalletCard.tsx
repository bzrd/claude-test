import { useState } from 'react';
import type { Wallet, PriceData } from '../types';
import { AddAssetForm } from './AddAssetForm';

interface Props {
  wallet: Wallet;
  prices: PriceData;
  onRemoveWallet: (id: string) => void;
  onAddAsset: (walletId: string, asset: { id: string; symbol: string; name: string; amount: number }) => void;
  onRemoveAsset: (walletId: string, assetId: string) => void;
  onUpdateAmount: (walletId: string, assetId: string, amount: number) => void;
}

export function WalletCard({
  wallet,
  prices,
  onRemoveWallet,
  onAddAsset,
  onRemoveAsset,
  onUpdateAmount,
}: Props) {
  const [addingAsset, setAddingAsset] = useState(false);
  const [editingAssetId, setEditingAssetId] = useState<string | null>(null);
  const [editAmount, setEditAmount] = useState('');

  const totalValue = wallet.assets.reduce((sum, asset) => {
    const price = prices[asset.id]?.usd ?? 0;
    return sum + asset.amount * price;
  }, 0);

  const startEdit = (assetId: string, currentAmount: number) => {
    setEditingAssetId(assetId);
    setEditAmount(String(currentAmount));
  };

  const saveEdit = (assetId: string) => {
    const val = parseFloat(editAmount);
    if (val > 0) {
      onUpdateAmount(wallet.id, assetId, val);
    }
    setEditingAssetId(null);
  };

  return (
    <div className="wallet-card">
      <div className="wallet-header">
        <div>
          <h2>{wallet.name}</h2>
          {wallet.address && (
            <span className="wallet-address" title={wallet.address}>
              {wallet.address.slice(0, 8)}...{wallet.address.slice(-6)}
            </span>
          )}
        </div>
        <div className="wallet-header-right">
          <span className="wallet-total">${totalValue.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</span>
          <button className="btn-danger" onClick={() => onRemoveWallet(wallet.id)} title="Wallet loeschen">
            Loeschen
          </button>
        </div>
      </div>

      {wallet.assets.length > 0 && (
        <table className="assets-table">
          <thead>
            <tr>
              <th>Asset</th>
              <th>Menge</th>
              <th>Preis</th>
              <th>24h</th>
              <th>Wert</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {wallet.assets.map((asset) => {
              const priceInfo = prices[asset.id];
              const price = priceInfo?.usd ?? 0;
              const change = priceInfo?.usd_24h_change ?? 0;
              const value = asset.amount * price;

              return (
                <tr key={asset.id}>
                  <td>
                    <div className="asset-info">
                      <span className="asset-name">{asset.name}</span>
                      <span className="asset-symbol">{asset.symbol}</span>
                    </div>
                  </td>
                  <td>
                    {editingAssetId === asset.id ? (
                      <input
                        type="number"
                        step="any"
                        className="edit-amount-input"
                        value={editAmount}
                        onChange={(e) => setEditAmount(e.target.value)}
                        onBlur={() => saveEdit(asset.id)}
                        onKeyDown={(e) => e.key === 'Enter' && saveEdit(asset.id)}
                        autoFocus
                      />
                    ) : (
                      <span
                        className="editable"
                        onClick={() => startEdit(asset.id, asset.amount)}
                        title="Klicken zum Bearbeiten"
                      >
                        {asset.amount.toLocaleString('en-US', { maximumFractionDigits: 8 })}
                      </span>
                    )}
                  </td>
                  <td>${price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
                  <td className={change >= 0 ? 'positive' : 'negative'}>
                    {change >= 0 ? '+' : ''}{change.toFixed(2)}%
                  </td>
                  <td className="value-cell">
                    ${value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </td>
                  <td>
                    <button
                      className="btn-icon btn-remove"
                      onClick={() => onRemoveAsset(wallet.id, asset.id)}
                      title="Asset entfernen"
                    >
                      x
                    </button>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      )}

      {wallet.assets.length === 0 && !addingAsset && (
        <p className="empty-state">Noch keine Assets. Fuege dein erstes Asset hinzu.</p>
      )}

      {addingAsset ? (
        <AddAssetForm
          walletId={wallet.id}
          onAdd={(wId, asset) => {
            onAddAsset(wId, asset);
            setAddingAsset(false);
          }}
          onCancel={() => setAddingAsset(false)}
        />
      ) : (
        <button className="btn-add-asset" onClick={() => setAddingAsset(true)}>
          + Asset hinzufuegen
        </button>
      )}
    </div>
  );
}
