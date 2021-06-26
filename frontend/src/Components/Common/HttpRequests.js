import axios from 'axios'
import {
    getToken,
    // removeUserSession
} from './Auth/Sessions'
// import history from '../../history';

const url = 'http://localhost:8000/api/'
const config = { headers: { 'Content-Type': 'application/json' } }
const token = getToken()
if (token) config.headers['Authorization'] = `Token ${token}`

const getProfile = () => axios.get(`${url}profile/`, config).then(res => res.data)
const getWallet = () => axios.get(`${url}wallet/`, config).then(res => res.data)
    // .catch(error => {
    //     if (error.response.status === 401) {
    //         removeUserSession()
    //         window.location.reload()
    //     }
    // });
const getRetrait = () => axios.get(`${url}retrait/`, config).then(res => res.data)
const getCategoryProd = () => axios.get(`${url}cate-produits/`).then(res => res.data)
const getCategoryStore = () => axios.get(`${url}cate-boutiques/`).then(res => res.data)
const getCategoryWork = () => axios.get(`${url}cate-works/`).then(res => res.data)
const getItem = (id) => axios.get(`${url}produits/${id}`).then(res => res.data)
const getBoutique = () => axios.get(`${url}boutiques/`).then(res => res.data)
const getBidGlobal = () => axios.get(`${url}deals/`).then(res => res.data)
const getBidProdDetail = (id) => axios.get(`${url}deal-detail/?id=${id}`).then(res => res.data)
    // const getBidWork = () => axios.get(`${url}works-deal/`).then(res => res.data)
const getLiveBidProd = (id) => axios.get(`${url}live-produit-deal/?bid=${id}`).then(res => res.data)
const getLiveBidWork = () => axios.get(`${url}live-work-deal/`).then(res => res.data)
export default { getProfile, getCategoryProd, getBidProdDetail, getCategoryStore, getCategoryWork, getWallet, getRetrait, getItem, getBoutique, getBidGlobal, getLiveBidProd, getLiveBidWork }