import api from "./api";

export const getLeaderboard = async () => {
  const response = await api.get("/leaderboard");

  console.log(response.data);

  return response.data;
};