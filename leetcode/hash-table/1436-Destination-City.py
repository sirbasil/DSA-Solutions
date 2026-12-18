class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        sources = set()

        for source, destination in paths:
            sources.add(source)

        for source, destination in paths:
            if destination not in sources:
                return destination
        