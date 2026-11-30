class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {

// Convert the arrary to set 
const numsConvertedTooSet = new Set(nums);

// Because sets are unique elements, any duplicates would be removed 
const numsArraryLength = nums.length
const numsSetLength = numsConvertedTooSet.size


// length of the arrary and set would differ = return true
if(numsArraryLength === numsSetLength){
return false;
}else{
    return true; 
}

    }

}

