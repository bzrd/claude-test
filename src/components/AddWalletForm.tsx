import { useState } from 'react';

interface Props {
  onAdd: (name: string, address: string) => void;
}

export function AddWalletForm({ onAdd }: Props) {
  const [name, setName] = useState('');
  const [address, setAddress] = useState('');
  const [open, setOpen] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    onAdd(name.trim(), address.trim());
    setName('');
    setAddress('');
    setOpen(false);
  };

  if (!open) {
    return (
      <button className="add-wallet-btn" onClick={() => setOpen(true)}>
        + Wallet hinzufuegen
      </button>
    );
  }

  return (
    <form className="add-wallet-form" onSubmit={handleSubmit}>
      <h3>Neue Wallet</h3>
      <div className="form-group">
        <label htmlFor="wallet-name">Name</label>
        <input
          id="wallet-name"
          type="text"
          placeholder="z.B. Meine Hauptwallet"
          value={name}
          onChange={(e) => setName(e.target.value)}
          autoFocus
        />
      </div>
      <div className="form-group">
        <label htmlFor="wallet-address">Adresse (optional)</label>
        <input
          id="wallet-address"
          type="text"
          placeholder="0x..."
          value={address}
          onChange={(e) => setAddress(e.target.value)}
        />
      </div>
      <div className="form-actions">
        <button type="submit" className="btn-primary">Hinzufuegen</button>
        <button type="button" className="btn-secondary" onClick={() => setOpen(false)}>
          Abbrechen
        </button>
      </div>
    </form>
  );
}
