import api from "./api";

export const getWonAuctions = async (userId) => {
  const response = await api.get(`/winner/user/${userId}`);
  return response.data;
};

export const completeAuction = async (auctionId) => {
  const response = await api.post(`/winner/${auctionId}`);
  return response.data;
};