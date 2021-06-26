import React, { useState, useEffect, useRef } from 'react'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import { Link } from 'react-router-dom';
import moment from 'moment';
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';

const BidTable = () => {
    const user = getUser()
    const token = getToken()
    // const userId = user.id

    const [bid, setBid] = useState([])
    const [load, setLoad] = useState(false)
    // const [temp, setTemp] = useState(0)

    // useEffect(()=>{
    //     setInterval(()=>{
    //         setTemp((prevTemp)=>prevTemp+1)
    //     }, 300000)
    // }, [])

    // useEffect(()=>{
    //     getbid()
    // }, [temp])

    useEffect(()=>{
        if (bid.length === 0) {
            getbid()
        }
    })


    const getbid = () => {
        request.getBidGlobal().then(res => setBid(res))
    }

    
    return (
        <>
            {/* <!--============= Upcoming Auction Section Starts Here =============--> */}
            <section className="upcoming-auction padding-top padding-bottom">
                <div className="container">
                    <div className="section-header">
                        <h2 className="title">Ventes aux enchères</h2>
                        {/* <p>Vous êtes invités à acheter ou à participer à l'une de nos prochaines ventes aux enchères.</p> */}
                        <p>Enchérissez et gagnez de bonnes affaires, notre processus d'enchères est simple, efficace et transparent</p>
                    </div>
                </div>
                <div className="filter-wrapper">
                    <div className="container">
                        <ul className="filter">
                            <li className="active">
                                <span><i className="fas fa-arrow-right"></i>Toute</span>
                            </li>
                            <li>
                                <span><i className="fas fa-gavel"></i>En direct</span>
                            </li>
                            <li>
                                <span><i className="fas fa-clock"></i>Terminer</span>
                            </li>
                            {/* <li>
                                <span><i className="fas fa-arrow-up"></i>A venir</span>
                            </li> */}
                        </ul>
                    </div>
                </div>
                <div className="container">
                    <div className="m--15">
                        <div className="auction-wrapper-5">
                        {bid.map((item) =>
                            <div key={item.id} className="auction-item-5">
                                <div className="auction-inner">
                                    <div className="upcoming-badge" title="Upcoming Auction">
                                        {item.is_work?
                                            <i className="fas fa-user-hard-hat"></i>
                                        :
                                            <i className="fas fa-gavel"></i>
                                        }
                                    </div>
                                    <div className="auction-thumb">
                                        <Link to="#"><img src={'http://localhost:8000' + item.image} alt="upcoming"/></Link>
                                        <Link to="#" className="rating"><i className="far fa-star"></i></Link>
                                    </div>
                                    <div className="auction-content">
                                        <div className="title-area">
                                            <h6 className="title">
                                                <Link to={`${item.is_work? 'travail/' + item.id : 'enchere/' + item.id}`}>{item.title}</Link>
                                            </h6>
                                            <div className="list-area">
                                                <span className="list-item">
                                                {item.is_work?
                                                    <>
                                                    <span className="list-id">categorie</span> {item.cate_name}
                                                    </>
                                                    :
                                                    <>
                                                    <span className="list-id">Etat</span> {item.etat_display}
                                                    </>
                                                }
                                                </span>
                                                <span className="list-item">
                                                    <span className="list-id">Adresse</span> {item.city_display}, {item.addresse}
                                                </span>
                                            </div>
                                        </div>
                                        <div className="bid-area">
                                            <div className="bid-inner">
                                                <div className="bid-amount">
                                                    <div className="icon">
                                                        <i className="fas fa-dollar-sign"></i>
                                                    </div>
                                                    <div className="amount-content">
                                                    {item.is_work?
                                                        <div className="current">le prix sera fixer par vous!!</div>
                                                        :
                                                        <div className="current">prix minimum</div>
                                                    }
                                                        {item.is_work?
                                                            <div className="amount">On attend que votre prix</div>
                                                        :
                                                            <div className="amount">{item.prix_estimation} HTG</div>
                                                        }
                                                    </div>
                                                </div>
                                                <div className="bid-amount">
                                                    <div className="icon">
                                                    {item.is_work?
                                                        <i className="fas fa-user-hard-hat"></i>
                                                    :
                                                        <i className="fas fa-gavel"></i>
                                                    }
                                                    </div>
                                                    <div className="amount-content">
                                                        <div className="current">Offre actuelle</div>
                                                        {item.is_work?
                                                            item.bid_work[0]?
                                                                <div className="amount">{item.bid_work[0]['prix']} HTG</div>  
                                                                :
                                                                <div className="amount">Soyez le premier à enchérir!</div>
                                                            :
                                                            item.bid_prod[0]?
                                                                <div className="amount">{item.bid_prod[0]['prix']} HTG</div>  
                                                                :
                                                                <div className="amount">Soyez le premier à enchérir!</div>
                                                        }
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                        {item.is_work?
                                            item.bid_work[0]?
                                                <div className="bid-count-area">
                                                    <span className="item">
                                                        <span className="left">Offres totales</span>{item.bid_work.length}
                                                    </span>
                                                    <span className="item">
                                                        <span className="left">Dernière offre </span>{moment(item.bid_work[0]['created_on']).fromNow()}
                                                    </span>
                                                </div>  
                                                :
                                                <div className="bid-count-area">
                                                    <span className="item">
                                                        <span className="left">Offres totales</span>0
                                                    </span>
                                                </div>
                                            :
                                            item.bid_prod[0]?
                                                <div className="bid-count-area">
                                                    <span className="item">
                                                        <span className="left">Offres totales</span>{item.bid_prod.length}
                                                    </span>
                                                    <span className="item">
                                                        <span className="left">Dernière offre </span>{moment(item.bid_prod[0]['created_on']).fromNow()}
                                                    </span>
                                                </div>
                                                :
                                                <div className="bid-count-area">
                                                    <span className="item">
                                                        <span className="left">Offres totales</span>0
                                                    </span>
                                                </div>
                                        }
                                    </div>
                                    <div className="auction-bidding">
                                        <span className="bid-title">{item.is_work? 'Ce travail' : "L'enchère"} terminera dans</span>
                                        <div className="countdown">
                                        {moment(item.end_at).endOf('hour').fromNow()}
                                        </div>
                                        <div className="bid-incr">
                                        {item.is_work?
                                            <p>Enchérir vers le <b>bas</b></p>
                                        :
                                            <p>Enchérir vers le <b>haut</b></p>
                                        }
                                        </div>
                                        <Link to={`${item.is_work? 'travail/' + item.id : 'enchere/' + item.id}`} className="custom-button">Soumettre une offre</Link>
                                    </div>
                                </div>
                            </div>
                        )}
                        </div>
                    </div>
                </div>
            </section>
            {/* <!--============= Upcoming Auction Section Ends Here =============--></div> */}
        </>
    )
}

export default BidTable;

