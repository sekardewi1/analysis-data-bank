import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Buat folder outputs kalau belum ada
os.makedirs("outputs", exist_ok=True)

# 1. Load Data
df = pd.read_excel("bank.xlsx")

print("🔍 Info Data")
print(df.info())
print(df.head())

# 2. Cek Missing Value
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Total transaksi
total_withdrawal = df["WITHDRAWAL AMT"].sum(skipna=True)
total_deposit = df["DEPOSIT AMT"].sum(skipna=True)

print(f"\n💰 Total Withdrawal: {total_withdrawal:,.0f}")
print(f"💰 Total Deposit: {total_deposit:,.0f}")

# 4. Distribusi jumlah deposit
plt.figure(figsize=(8,5))
sns.histplot(df["DEPOSIT AMT"].dropna(), bins=50, kde=True)
plt.title("Distribusi Jumlah Deposit")
plt.xlabel("Nominal Deposit")
plt.ylabel("Frekuensi")
plt.savefig("outputs/deposit_distribution.png")
plt.show()

# 5. Distribusi jumlah withdrawal
plt.figure(figsize=(8,5))
sns.histplot(df["WITHDRAWAL AMT"].dropna(), bins=50, kde=True, color="red")
plt.title("Distribusi Jumlah Withdrawal")
plt.xlabel("Nominal Withdrawal")
plt.ylabel("Frekuensi")
plt.savefig("outputs/withdrawal_distribution.png")
plt.show()

# 6. Tren saldo nasabah
plt.figure(figsize=(12,6))
df.groupby("DATE")["BALANCE AMT"].last().plot()
plt.title("Tren Saldo Harian")
plt.xlabel("Tanggal")
plt.ylabel("Saldo (Rp)")
plt.savefig("outputs/trend_saldo.png")
plt.show()
