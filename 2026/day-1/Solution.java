import java.util.ArrayList;
import java.util.HashMap;

Integer solvePart1(Collection<String> ids) {
    Map<String, Integer> frequency = new HashMap<>();
    for (var id : ids) {
        frequency.putIfAbsent(id, 0);
        frequency.computeIfPresent(id, (k, v) -> v + 1);
    }

    List<Integer> mostCommonIds = new ArrayList<>();
    for (int i = 0; i < 3; i++) {
        var maxEntry = frequency.entrySet().stream()
                .max(Map.Entry.comparingByValue()).orElseThrow();
        String maxId = maxEntry.getKey();
        mostCommonIds.add(Integer.valueOf(maxId));
        frequency.remove(maxId);
    }
    return mostCommonIds.stream().reduce((x, y) -> x * y).orElse(0);
}

Integer solvePart2(Collection<String> ids) {
    Map<String, Integer> frequency = new HashMap<>();
    for (var id : ids) {
        frequency.putIfAbsent(id, 0);
        frequency.computeIfPresent(id, (k, v) -> v + 1);
    }

    List<Integer> mostCommonIds = new ArrayList<>();
    for (int i = 0; i < 3; i++) {
        var minEntry = frequency.entrySet().stream()
                .min(Map.Entry.comparingByValue()).orElseThrow();
        String minId = minEntry.getKey();
        mostCommonIds.add(Integer.valueOf(minId));
        frequency.remove(minId);
    }
    return mostCommonIds.stream().reduce((x, y) -> x * y).orElse(0);
}

void main(String[] args) {
    // read input.txt
    Path path = Path.of("input.txt");
    List<String> ids;
    try {
        String data = Files.readString(path);
        ids = Arrays.asList(data.split("\n")).stream().map(id -> id.strip()).toList();
    } catch (IOException e) {
        IO.println(e.getMessage());
        return;
    }

    var answer = solvePart1(ids);
    IO.println("Part 1 answer: " + answer);
    answer = solvePart2(ids);
    IO.println("Part 2 answer: " + answer);
}
