from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # sayı -> index (Key: sayı, Value: index)
        seen = {}

        for i, x in enumerate(nums):
            need = target - x  # x'in yanında olması gereken sayı (tamamlayıcı)

            # need (ihtiyaç duyulan sayı) daha önce görüldüysek, çözüm bulundu
            if need in seen:
                return [seen[need], i]

            # x'i daha sonra lazım olabilir diye kaydet
            seen[x] = i

        return []  # Çözüm bulunamazsa boş liste döndür

# --- Test Alanı (VS Code'da çalıştırmak için) ---
if __name__ == "__main__":
    sol = Solution()

    print("--- 1. Two Sum Test Sonuçları ---")

    # Example 1
    # Input: nums = [2,7,11,15], target = 9
    res1 = sol.twoSum([2, 7, 11, 15], 9)
    print(f"Example 1: Input: [2,7,11,15], Target: 9 => Output: {res1}")

    # Example 2
    # Input: nums = [3,2,4], target = 6
    res2 = sol.twoSum([3, 2, 4], 6)
    print(f"Example 2: Input: [3,2,4], Target: 6 => Output: {res2}")

    # Example 3
    # Input: nums = [3,3], target = 6
    res3 = sol.twoSum([3, 3], 6)
    print(f"Example 3: Input: [3,3], Target: 6 => Output: {res3}")