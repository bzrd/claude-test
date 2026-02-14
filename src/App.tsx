import { useWallets } from './hooks/useWallets';
import { usePrices } from './hooks/usePrices';
import { PortfolioSummary } from './components/PortfolioSummary';
import { WalletCard } from './components/WalletCard';
import { AddWalletForm } from './components/AddWalletForm';
import './App.css';

function App() {
  const { wallets, addWallet, removeWallet, addAsset, removeAsset, updateAssetAmount } = useWallets();
  const { prices, loading, error, refresh } = usePrices(wallets);

  return (
    <div className="app">
      <header className="app-header">
        <h1>Crypto Wallet Tracker</h1>
      </header>

      <main className="app-main">
        <PortfolioSummary
          wallets={wallets}
          prices={prices}
          loading={loading}
          onRefresh={refresh}
        />

        {error && (
          <div className="error-banner">
            Fehler beim Laden der Preise: {error}
          </div>
        )}

        <div className="wallets-list">
          {wallets.map((wallet) => (
            <WalletCard
              key={wallet.id}
              wallet={wallet}
              prices={prices}
              onRemoveWallet={removeWallet}
              onAddAsset={addAsset}
              onRemoveAsset={removeAsset}
              onUpdateAmount={updateAssetAmount}
            />
          ))}
        </div>

        <AddWalletForm onAdd={addWallet} />
      </main>
    </div>
  );
}

export default App;
