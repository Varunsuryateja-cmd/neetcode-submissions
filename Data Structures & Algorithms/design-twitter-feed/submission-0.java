

class Twitter {
    private static class Tweet {
        int time;
        int tweetId;
        int userId;
        int idx; // index in user's tweet list

        Tweet(int time, int tweetId, int userId, int idx) {
            this.time = time;
            this.tweetId = tweetId;
            this.userId = userId;
            this.idx = idx;
        }
    }

    private int time;
    private Map<Integer, Set<Integer>> followMap;
    private Map<Integer, List<Tweet>> tweetMap;

    public Twitter() {
        this.time = 0;
        this.followMap = new HashMap<>();
        this.tweetMap = new HashMap<>();
    }

    public void postTweet(int userId, int tweetId) {
        followMap.computeIfAbsent(userId, k -> new HashSet<>()).add(userId);
        List<Tweet> userTweets = tweetMap.computeIfAbsent(userId, k -> new ArrayList<>());
        int idx = userTweets.size();
        userTweets.add(new Tweet(time++, tweetId, userId, idx));
    }

    public List<Integer> getNewsFeed(int userId) {
        List<Integer> res = new ArrayList<>();
        Set<Integer> followees = followMap.get(userId);
        if (followees == null || followees.isEmpty()) {
            return res;
        }

        // Max-heap by tweet timestamp (most recent first)
        PriorityQueue<Tweet> maxHeap = new PriorityQueue<>((a, b) -> Integer.compare(b.time, a.time));

        for (int followeeId : followees) {
            List<Tweet> tweets = tweetMap.get(followeeId);
            if (tweets != null && !tweets.isEmpty()) {
                int lastIdx = tweets.size() - 1;
                Tweet latest = tweets.get(lastIdx);
                maxHeap.offer(new Tweet(latest.time, latest.tweetId, followeeId, lastIdx));
            }
        }

        while (!maxHeap.isEmpty() && res.size() < 10) {
            Tweet current = maxHeap.poll();
            res.add(current.tweetId);

            if (current.idx > 0) {
                int nextIdx = current.idx - 1;
                Tweet prevTweet = tweetMap.get(current.userId).get(nextIdx);
                maxHeap.offer(new Tweet(prevTweet.time, prevTweet.tweetId, current.userId, nextIdx));
            }
        }

        return res;
    }

    public void follow(int followerId, int followeeId) {
        followMap.computeIfAbsent(followerId, k -> new HashSet<>()).add(followerId);
        followMap.get(followerId).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        if (followerId == followeeId) {
            return;
        }
        Set<Integer> followees = followMap.get(followerId);
        if (followees != null) {
            followees.remove(followeeId);
        }
    }
}