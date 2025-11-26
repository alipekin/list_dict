# list_ornek.py

# 1) Liste oluşturma
nums = [10, 20, 30, 40, 50]
print("Başlangıç listesi:", nums)


# 2) ERİŞİM (index)
print("nums[0] =", nums[0])    
print("nums[2] =", nums[2])    
print("nums[-1] =", nums[-1])   

# 3) ERİŞİM (slice / dilimleme)
print("nums[1:4] =", nums[1:4])  
print("nums[:3]  =", nums[:3])    
print("nums[3:]  =", nums[3:])    
print("nums[::-1] =", nums[::-1]) 

print("\n--- EKLEME ÖRNEKLERİ ---")
# 4) EKLEME (append)
nums.append(60)
print("append(60) sonrası:", nums)

# 5) EKLEME (insert)
nums.insert(1, 15) 
print("insert(1, 15) sonrası:", nums)

# 6) EKLEME (extend)
nums.extend([70, 80])
print("extend([70, 80]) sonrası:", nums)

print("\n--- ÇIKARMA ÖRNEKLERİ ---")

# Güncelleme

nums[0] = 100

nums[1:3] = [200, 250]
# 7) ÇIKARMA (remove - değere göre)
nums.remove(30)  
print("remove(30) sonrası:", nums)

# 8) ÇIKARMA (pop - indexe göre)
silinen = nums.pop(2)  
print("pop(2) ile silinen:", silinen)
print("pop(2) sonrası liste:", nums)

# 9) ÇIKARMA (pop - sondan)
son = nums.pop() 
print("pop() ile silinen son eleman:", son)
print("pop() sonrası liste:", nums)

# 10) Dilim silme (del)
del nums[1:3]   
print("del nums[1:3] sonrası:", nums)

print("\n--- DİĞER FAYDALI İŞLEMLER ---")
# 11) Eleman var mı? (in)
print("50 listede var mı?", 50 in nums)

nums.extend([10, 50, 50])
print("Yeni liste:", nums)

# 12) Eleman sayısını bulma (count)
print("10 sayısı kaç kere geçiyor?", nums.count(10))
print("50 sayısı kaç kere geçiyor?", nums.count(50))

# 13) Sıralama (küçükten büyüğe)
nums.sort()
print("Küçükten büyüğe sıralı:", nums)

# 14) Ters sıralama (büyükten küçüğe)
nums.sort(reverse=True)
print("Büyükten küçüğe sıralı:", nums)

nums.clear()
print("clear() sonrası liste:", nums) 
