import type { Wallet } from '../types';

const STORAGE_KEY = 'crypto-wallet-tracker';

export function loadWallets(): Wallet[] {
  const data = localStorage.getItem(STORAGE_KEY);
  if (!data) return [];
  try {
    return JSON.parse(data);
  } catch {
    return [];
  }
}

export function saveWallets(wallets: Wallet[]): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(wallets));
}
