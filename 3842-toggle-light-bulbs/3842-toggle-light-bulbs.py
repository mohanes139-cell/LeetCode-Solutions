class Solution(object):
  def toggleLightBulbs(self, bulbs):
    """
        :type bulbs: List[int]
        :rtype: List[int]
        """
    # Bulbs are numbered 1 to 100, all initially off (False)
    state = [False] * 101

    for b in bulbs:
      state[b] = not state[b]

    # Collect indices of bulbs that remain on (naturally sorted)
    return [i for i in range(1, 101) if state[i]]