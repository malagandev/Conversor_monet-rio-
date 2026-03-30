
unidade_monetaria = int(input("Digite a unidade monetária correspondente:  1.Real\n2.Dólar\n3.Euro"))
conversao_monetaria = int(input("Digite a conversão monetária correspondente:  1.Real\n2.Dólar\n3.Euro"))

real_to_real = unidade_monetaria * 1
real_to_dolar = unidade_monetaria * 5.24
real_to_euro  = unidade_monetaria *  6.01

dolar_to_dolar = unidade_monetaria * 1
dolar_to_real = unidade_monetaria  * 0.19
dolar_to_euro = unidade_monetaria  * 1.15

euro_to_euro = unidade_monetaria * 1
euro_to_real = unidade_monetaria * 0.17
euro_to_dolar = unidade_monetaria * 0.19



# Conversão do real:
if unidade_monetaria == 1 and  conversao_monetaria ==1:
    print(f"From R$ to R$:{real_to_real}")

elif unidade_monetaria == 1 and conversao_monetaria ==2:
    print(f"From R$ to U$:{real_to_dolar}")

elif unidade_monetaria == 1 and conversao_monetaria ==3:
    print(f"From R$ to €:{real_to_euro}")

# Converão do dólar:
if unidade_monetaria == 2 and  conversao_monetaria ==2:
    print(f"From U$ to U$:{dolar_to_dolar}")

elif unidade_monetaria == 2 and conversao_monetaria ==1:
    print(f"From U$ to R$:{dolar_to_real}")

elif unidade_monetaria == 2 and conversao_monetaria ==3:
    print(f"From U$ to €:{dolar_to_euro}")

# Conversão do Euro:
if unidade_monetaria == 3 and  conversao_monetaria ==3:
    print(f"From € to €:{euro_to_euro}")

elif unidade_monetaria == 3 and conversao_monetaria ==1:
    print(f"From € to R$:{euro_to_real}")

elif unidade_monetaria == 3 and conversao_monetaria ==2:
    print(f"From € to U$:{euro_to_dolar}")

