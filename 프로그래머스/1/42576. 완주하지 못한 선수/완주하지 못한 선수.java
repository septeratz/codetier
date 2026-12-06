import java.util.HashMap;
import java.util.Map;

class Solution {
    public String solution(String[] participant, String[] completion) {
        
        HashMap<String, Integer> counts = new HashMap<>();
        for (String name : participant) {
            counts.put(name, counts.getOrDefault(name, 0) + 1);
        }
        
        for(String i : completion){
            if (counts.containsKey(i)){
                counts.put(i, counts.get(i) - 1);
            }
        }
        
        for (Map.Entry<String, Integer> entry : counts.entrySet()) {
            if (entry.getValue() > 0){
                return entry.getKey();
            }
        }
        
        
        return "";
    }
}