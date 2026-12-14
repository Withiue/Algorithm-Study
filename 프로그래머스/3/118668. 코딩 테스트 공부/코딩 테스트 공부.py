def solution(alp, cop, problems):
    # 모든 문제를 풀기 위해 필요한 최대 알고력과 코딩력
    max_alp = max(problem[0] for problem in problems)
    max_cop = max(problem[1] for problem in problems)

    # 초기 능력치가 목표보다 높은 경우 처리
    alp = min(alp, max_alp)
    cop = min(cop, max_cop)

    # dp[i][j]: 알고력 i, 코딩력 j에 도달하는 최소 시간
    dp = [[float('inf')] * (max_cop + 1) for _ in range(max_alp + 1)]
    dp[alp][cop] = 0

    for i in range(alp, max_alp + 1):
        for j in range(cop, max_cop + 1):

            # 1. 알고력 공부하기
            if i < max_alp:
                dp[i + 1][j] = min(dp[i + 1][j], dp[i][j] + 1)

            # 2. 코딩력 공부하기
            if j < max_cop:
                dp[i][j + 1] = min(dp[i][j + 1], dp[i][j] + 1)

            # 3. 현재 능력치로 풀 수 있는 문제 풀기
            for alp_req, cop_req, alp_rwd, cop_rwd, cost in problems:
                if i >= alp_req and j >= cop_req:

                    # 목표 능력치를 초과하지 않도록 제한
                    next_alp = min(i + alp_rwd, max_alp)
                    next_cop = min(j + cop_rwd, max_cop)

                    # 문제를 푸는 데 걸리는 시간을 더해 최솟값 갱신
                    dp[next_alp][next_cop] = min(
                        dp[next_alp][next_cop],
                        dp[i][j] + cost
                    )

    return dp[max_alp][max_cop]