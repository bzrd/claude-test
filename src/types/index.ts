export interface CryptoAsset {
  id: string;
  symbol: string;
  name: string;
  amount: number;
}

export interface Wallet {
  id: string;
  name: string;
  address: string;
  assets: CryptoAsset[];
}

export interface PriceData {
  [coinId: string]: {
    usd: number;
    usd_24h_change: number;
  };
}
