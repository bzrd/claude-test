import { useState, useEffect, useCallback } from 'react';
import type { Wallet, CryptoAsset } from '../types';
import { loadWallets, saveWallets } from '../utils/storage';

export function useWallets() {
  const [wallets, setWallets] = useState<Wallet[]>([]);

  useEffect(() => {
    setWallets(loadWallets());
  }, []);

  useEffect(() => {
    saveWallets(wallets);
  }, [wallets]);

  const addWallet = useCallback((name: string, address: string) => {
    const wallet: Wallet = {
      id: crypto.randomUUID(),
      name,
      address,
      assets: [],
    };
    setWallets((prev) => [...prev, wallet]);
    return wallet.id;
  }, []);

  const removeWallet = useCallback((id: string) => {
    setWallets((prev) => prev.filter((w) => w.id !== id));
  }, []);

  const addAsset = useCallback(
    (walletId: string, asset: Omit<CryptoAsset, 'id'>) => {
      setWallets((prev) =>
        prev.map((w) => {
          if (w.id !== walletId) return w;
          const existing = w.assets.find((a) => a.symbol === asset.symbol);
          if (existing) {
            return {
              ...w,
              assets: w.assets.map((a) =>
                a.symbol === asset.symbol
                  ? { ...a, amount: a.amount + asset.amount }
                  : a
              ),
            };
          }
          return {
            ...w,
            assets: [...w.assets, { ...asset, id: crypto.randomUUID() }],
          };
        })
      );
    },
    []
  );

  const removeAsset = useCallback((walletId: string, assetId: string) => {
    setWallets((prev) =>
      prev.map((w) => {
        if (w.id !== walletId) return w;
        return { ...w, assets: w.assets.filter((a) => a.id !== assetId) };
      })
    );
  }, []);

  const updateAssetAmount = useCallback(
    (walletId: string, assetId: string, amount: number) => {
      setWallets((prev) =>
        prev.map((w) => {
          if (w.id !== walletId) return w;
          return {
            ...w,
            assets: w.assets.map((a) =>
              a.id === assetId ? { ...a, amount } : a
            ),
          };
        })
      );
    },
    []
  );

  return { wallets, addWallet, removeWallet, addAsset, removeAsset, updateAssetAmount };
}
