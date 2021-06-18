import React, { useState, useEffect, useRef } from 'react'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import { Link } from 'react-router-dom';
import moment from 'moment';
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';

const ProdSection1 = () => {
    const user = getUser()
    const token = getToken()
    // const userId = user.id

    const [item, setItem] = useState([])
    const [load, setLoad] = useState(false)
    const [temp, setTemp] = useState(0)

    useEffect(()=>{
        setInterval(()=>{
            setTemp((prevTemp)=>prevTemp+1)
        }, 300000)
    }, [])

    useEffect(()=>{
        getitem()
    }, [temp])


    const getitem = () => {
        request.getItem().then(res => setItem(res))
    }

    
    return (
        <>
            {/* <!--============= Popular Auction Section Starts Here =============--> */}
            <section className="popular-auction  padding-top pos-rel">
                <div className="popular-bg bg_img" 
                style={{backgroundImage: "url(" + "http://188.225.18.145/assets/images/auction/popular/popular-bg.png" + ")"}}></div>
                <div className="container">
                    <div className="section-header cl-white">
                        <span className="cate">Quelques produits qui pourraient vous intéresser</span>
                        <h2 className="title">Produits recents</h2>
                        <p>Achetez des produits près de chez vous, payez avec moncash et attendez votre livraison, c'est encore plus facile avec UpDeal.</p>
                    </div>
                    <div className="popular-auction-wrapper">
                        <div className="row justify-content-">
                            {item.map((item) =>
                                <div key={item.id} className="col-lg-6">
                                    <div className="auction-item-3">
                                        <div className="auction-thumb">
                                            <Link to="/"><img src={item.image} alt="popular"/></Link>
                                            <Link to="/" className="rating bid"><i className="far fa-star" style={{color: 'white'}}></i></Link>
                                        </div>
                                        <div className="auction-content">
                                            <h6 className="title">
                                                <Link to="/">
                                                    {item.title}
                                                </Link>
                                            </h6>
                                            <div className="bid-amount">
                                                <div className="icon">
                                                <i className="fas fa-dollar-sign"></i>
                                                </div>
                                                <div className="amount-content">
                                                    <div className="current">Prix du produits</div>
                                                    {item.prix_reduction? 
                                                        <>
                                                            <div className="amount">{item.prix_reduction} HTG</div>
                                                            <div className="amount"><del style={{fontSize: 16, color: 'red'}}>{item.prix} HTG</del></div>
                                                        </>
                                                    :
                                                        <div className="amount">{item.prix} HTG</div>
                                                    }
                                                </div>
                                            </div>
                                            <div className="bids-area">
                                                <span className="total-bids">Adresse: </span> {item.city_display}, {item.addresse}
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </section>
            {/* <!--============= Popular Auction Section Ends Here =============--> */}
        </>
    )
}

export default ProdSection1;

