class Twitter:

    def __init__(self):
        self.time=0
        self.tweets={}
        self.following={}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time+=1
        if userId not in self.tweets:
            self.tweets[userId]=[]
        self.tweets[userId].append((self.time,tweetId))
    def getNewsFeed(self, userId: int) -> list[int]:
        users=self.following.get(userId,set()) | {userId}
        tweets=[]
        for user in users:
            tweets.extend(self.tweets.get(user,[]))
        tweets.sort(reverse=True)
        return[tweetId for time, tweetId in tweets[:10]]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId]=set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].discard(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)