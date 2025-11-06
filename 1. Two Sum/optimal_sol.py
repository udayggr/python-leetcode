def two_sum(nums,target):
    hashmap={}
    for i in range(len(nums)):
        print(target-nums[i])
        if target-nums[i] in hashmap:
            return [hashmap[target-nums[i]],i]
        hashmap[nums[i]]=i
    return None


print(two_sum([2,7,11,15],9))

