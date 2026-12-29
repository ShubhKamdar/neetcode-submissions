
import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.count = 0
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.count, tweetId))
        self.count += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        heap = []

        self.followMap[userId].add(userId)

        for followeeId in self.followMap[userId]:
            if self.tweetMap[followeeId]:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetId = self.tweetMap[followeeId][index]

                heap.append((-count, tweetId, followeeId, index))

        heapq.heapify(heap)

        while heap and len(result) < 10:
            count, tweetId, followeeId, index = heapq.heappop(heap)

            result.append(tweetId)

            if index > 0:
                index -= 1
                count, tweetId = self.tweetMap[followeeId][index]

                heapq.heappush(heap, (-count, tweetId, followeeId, index))

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
