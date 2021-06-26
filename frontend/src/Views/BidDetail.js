import React, { useState, useEffect, useRef } from 'react'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import { useParams } from 'react-router-dom';
import { Link } from 'react-router-dom';
import moment from 'moment';
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';
import OwlCarousel from 'react-owl-carousel';

const BidDetail = () => {
    const user = getUser()
    const token = getToken()
    const { id } = useParams()
    // const userId = user.id

    const [item, setItem] = useState([])
    const [bid, setBid] = useState([])
    const [load, setLoad] = useState(false)
    const [temp, setTemp] = useState(0)
    const [bidInput, setBidInput] = useState('')

    useEffect(()=>{
        setInterval(()=>{
            setTemp((prevTemp)=>prevTemp+1)
        }, 5000)
    }, [])

    useEffect(()=>{
        if (item.length === 0) {
            getbidproddetail()
        }
        getbid()
    }, [temp])


    const getbidproddetail = () => {
        request.getBidProdDetail(id).then(res => setItem(res))
    }

    const getbid = () => {
        request.getLiveBidProd(id).then(res => setBid(res))
    }

    const [widthdl, setWidth] = useState(window.innerWidth);
    
    useEffect(() => {
        window.addEventListener('resize', handleWindowSizeChange);
        return () => {
            window.removeEventListener('resize', handleWindowSizeChange);
        }
    }, []);

    const handleWindowSizeChange = () => {
            setWidth(window.innerWidth);
    }

    const handleInputChange = (ev) => {
        if (ev.target.name === 'bidInput') setBidInput(ev.target.value)
    }

    const handleSubmit = () => {
        let formData = new FormData()
        formData.append('montant', bidInput)
        formData.append('bidla', id) 
        const config = { headers: { 'Content-Type': 'application/json' } }
        if (token) config.headers['Authorization'] = `Bearer ${token}`
        if (bidInput !== undefined) {
            setLoad(true)
            axios.post(`http://localhost:8000/api/new-bid/`, formData, config)
            .then(res => {
                setLoad(false)
            })
            .catch(err => {
                setLoad(false)
                alert("Vous devez miser vers le haut")
            })
        } else {
            alert("vous devrier entrer un montant avant de presser le bouton, Merci!")
        }
    }

    if (item.length !== 0) {
        return (
            <>
                {/* <!--============= Hero Section Starts Here =============--> */}
                <div className="hero-section">
                    {/* <div className="container">
                        <ul className="breadcrumb">
                            <li>
                                <Link to="/">Home</Link>
                            </li>
                            <li>
                                <Link to="/">Pages</Link>
                            </li>
                            <li>
                                <span>S'identifier</span>
                            </li>
                        </ul>
                    </div> */}
                    <div className="bg_img hero-bg bottom_center" style={{backgroundImage: "url(" + "http://188.225.18.145/assets/images/banner/hero-bg.png" + ")"}}></div>
                </div>
                {/* <!--============= Hero Section Ends Here =============--> */}
    
    
                {/* <!--============= Product Details Section Starts Here =============--> */}
                <section className="product-details padding-bottom mt--100 mt-lg--500">
                    <div className="container">
                        <div className="product-details-slider-top-wrapper">
                            <OwlCarousel loop autoplay dots={false} items={1} animateIn className="product-details-slider owl-theme owl-carousel" id="sync1">
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product1.png" alt="product"/>
                                    </div>
                                </div>
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product2.png" alt="product"/>
                                    </div>
                                </div>
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product3.png" alt="product"/>
                                    </div>
                                </div>
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product4.png" alt="product"/>
                                    </div>
                                </div>
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product5.png" alt="product"/>
                                    </div>
                                </div>
                                <div className="slide-top-item">
                                    <div className="slide-inner">
                                        <img src="http://188.225.18.145/assets/images/product/product6.png" alt="product"/>
                                    </div>
                                </div>
                            </OwlCarousel>
                        </div>
    
                        <div className="row mt-40-60-80">
                            <div className="col-lg-8">
                                <div className="product-details-content">
                                    <div className="product-details-header">
                                        <h2 className="title">{item.title}</h2>
                                        <ul>
                                            <li>Listing ID: {item.id}</li>
                                            <li>Item #: {item.ref_code}</li>
                                        </ul>
                                    </div>
                                    <ul className="price-table mb-30">
                                        <li className="header">
                                            <h5 className="current">Estimation</h5>
                                            <h3 className="price">{item.prix_estimation} HTG</h3>
                                        </li>
                                        <li>
                                            <span className="details">L'etat du produit:</span>
                                            <h5 className="info">{item.etat_display}</h5>
                                        </li>
                                        <li>
                                            <span className="details">Adresse:</span>
                                            <h5 className="info">{item.city_display}, {item.addresse}</h5>
                                        </li>
                                    </ul>
                                    <div className="product-bid-area">
                                    <section className="chatbox">
                                        <section className="chat-window">
                                        {bid.map((item) =>
                                            item.user === user.id?
                                            <article className="msg-container msg-self">
                                                <div className="msg-box">
                                                <div className="flr">
                                                    <div className="messages">
                                                    <p className="msg" style={{color: 'white'}}>
                                                        {item.prix} HTG
                                                    </p>
                                                    </div>
                                                    <span className="timestamp"><span className="posttime" style={{color: '#cacaca'}}>{moment(item.updated_on).fromNow()}</span></span>
                                                </div>
                                                <img className="user-img" src="//gravatar.com/avatar/56234674574535734573000000000001?d=retro" />
                                                </div>
                                            </article>
                                        :
                                            <article className="msg-container msg-remote">
                                                <div className="msg-box">
                                                <img className="user-img" src="//gravatar.com/avatar/00034587632094500000000000000000?d=retro" />
                                                <div className="flr">
                                                    <div className="messages">
                                                    <p className="msg">
                                                        {item.prix} HTG
                                                    </p>
                                                    </div>
                                                    <span className="timestamp"><span className="username">{item.user_name}</span>&bull;<span className="posttime">{moment(item.updated_on).fromNow()}</span></span>
                                                </div>
                                                </div>
                                            </article>
                                        )}
                                        
                                        </section>
                                    </section>

                                        
                                        <form className="product-bid-form">
                                            <div className="search-icon">
                                                <img src="http://188.225.18.145/assets/images/product/search-icon.png" alt="product"/>
                                            </div>
                                            <input type="text" name="bidInput" onChange={handleInputChange} value={bidInput} placeholder="Entrer le montant"/>
                                            <button onClick={handleSubmit} type="submit" disabled={load} className="custom-button">Soumettre l'offre</button>
                                        </form>
                                    </div>
                                    <div className="buy-now-area">
                                        {/* <a href="#0" className="custom-button">Buy Now: $4,200</a> */}
                                        <a href="#0" className="rating custom-button active border"><i className="fas fa-star"></i> Ajouter à la liste de souhaits</a>
                                        <div className="share-area">
                                            <span>Partager à:</span>
                                            <ul>
                                                <li>
                                                    <a href="#0"><i className="fab fa-facebook-f"></i></a>
                                                </li>
                                                <li>
                                                    <a href="#0"><i className="fab fa-twitter"></i></a>
                                                </li>
                                                <li>
                                                    <a href="#0"><i className="fab fa-linkedin-in"></i></a>
                                                </li>
                                                <li>
                                                    <a href="#0"><i className="fab fa-instagram"></i></a>
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <div className="col-lg-4">
                                <div className="product-sidebar-area">
                                    <div className="product-single-sidebar mb-3">
                                        <h6 className="title">Cette vente aux enchères se termine dans:</h6>
                                        <div className="countdown">
                                            {moment(item.end_at).endOf('hour').fromNow()}
                                        </div>
                                        <div className="side-counter-area">
                                            <div className="side-counter-item">
                                                <div className="thumb">
                                                    <img src="http://188.225.18.145/assets/images/product/icon1.png" alt="product"/>
                                                </div>
                                                <div className="content">
                                                    <h3 className="count-title"><span className="counter">61</span></h3>
                                                    <p>Soumissionnaires actifs</p>
                                                </div>
                                            </div>
                                            <div className="side-counter-item">
                                                <div className="thumb">
                                                    <img src="http://188.225.18.145/assets/images/product/icon2.png" alt="product"/>
                                                </div>
                                                <div className="content">
                                                    <h3 className="count-title"><span className="counter">203</span></h3>
                                                    <p>En train de regarder</p>
                                                </div>
                                            </div>
                                            <div className="side-counter-item">
                                                <div className="thumb">
                                                    <img src="http://188.225.18.145/assets/images/product/icon3.png" alt="product"/>
                                                </div>
                                                <div className="content">
                                                    <h3 className="count-title"><span className="counter">82</span></h3>
                                                    <p>Offres totales</p>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                    <a href="#0" className="cart-link">Voir les frais d'expédition, de paiement et de vente aux enchères</a>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div className="product-tab-menu-area mb-40-60 mt-70-100">
                        <div className="container">
                            <ul className="product-tab-menu nav nav-tabs">
                                <li>
                                    <a href="#details" className="active" data-toggle="tab">
                                        <div className="thumb">
                                            <img src="http://188.225.18.145/assets/images/product/tab1.png" alt="product"/>
                                        </div>
                                        <div className="content">Description</div>
                                    </a>
                                </li>
                                <li>
                                    <a href="#delevery" data-toggle="tab">
                                        <div className="thumb">
                                            <img src="http://188.225.18.145/assets/images/product/tab2.png" alt="product"/>
                                        </div>
                                        <div className="content">Options de livraison</div>
                                    </a>
                                </li>
                                <li>
                                    <a href="#questions" data-toggle="tab">
                                        <div className="thumb">
                                            <img src="http://188.225.18.145/assets/images/product/tab4.png" alt="product"/>
                                        </div>
                                        <div className="content">Questions </div>
                                    </a>
                                </li>
                            </ul>
                        </div>
                    </div>
                    <div className="container">
                        <div className="tab-content">
                            <div className="tab-pane fade show active" id="details">
                                <div className="tab-details-content">
                                    <div className="header-area">
                                        <h3 className="title">{item.title}</h3>
                                        <div className="item">
                                            <table className="product-info-table">
                                                <tbody>
                                                    <tr>
                                                        <th>Condition</th>
                                                        <td>New</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Mileage</th>
                                                        <td>15,000 miles</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Year</th>
                                                        <td>09-2017</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Engine</th>
                                                        <td>I-4 1,5 l</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Fuel</th>
                                                        <td>Regular</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Transmission</th>
                                                        <td>Automatic</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Color</th>
                                                        <td>Blue</td>
                                                    </tr>
                                                    <tr>
                                                        <th>Doors</th>
                                                        <td>5</td>
                                                    </tr>
                                                </tbody>
                                            </table>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Les unités NYC Fleet / DCAS peuvent être situées à l'un des deux emplacements suivants :</h5>
                                            <ul>
                                                <li>Brooklyn, NY (1908 Shore Parkway)</li>
                                                <li>Medford, NY (66 Peconic Ave)</li>
                                            </ul>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Cette unité est située à:</h5>
                                            <ul>
                                                <li>Kenben Industries Ltd.</li>
                                                <li>1908 Shore Parkway</li>
                                                <li>Brooklyn, NY 11214</li>
                                            </ul>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Acceptation de la condition - Inspection / aperçu de l'acheteur</h5>
                                            <p>Les véhicules et les équipements présentent souvent une usure significative.Les actifs sont vendus comme sans garantie, express ou implicite, et nous vous recommandons vivement de les prévisualiser avant d'enchérir.La période de prévisualisation est la seule opportunité
                                                inspecter un atout pour vérifier la condition et la pertinence.Aucun remboursement, ajustements ou retours seront divertis. </p>
                                            <p>Preview de véhicule Les inspections du véhicule peuvent être effectuées à l'emplacement ci-dessous le lundi et mardi de 10h à 14h.Voir les règles de prévisualisation ici.</p>
                                            <ul>
                                                <li>Kenben Industries Ltd.</li>
                                                <li>1908 Shore Parkway</li>
                                                <li>Brooklyn, NY 11214</li>
                                            </ul>
                                            <p>L'acheteur est responsable de tous les frais de stockage au moment de la prise en charge.Voir ci-dessus dans des moments de prise en charge importants pour des exigences spécifiques pour cet actif, mais généralement les actifs doivent être récupérés dans les 2 jours ouvrables de paiement autrement.
                                                Des frais de stockage supplémentaires seront appliqués.</p>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Legal Notice</h5>
                                            <p>Les véhicules peuvent ne pas être entraînés du lot sauf avec une plaque de concessionnaire apposée.Par la loi, les véhicules ne sont pas autorisés à être garés ou à conduire dans les rues de New York sans enregistrement ni plaques enregistrées au véhicule.
                                                Si l'acheteur ne peut pas obtenir l'enregistrement et les plaques requises avant de ramasser, ils devraient avoir le véhicule remorqué à leurs propres frais.L'acheteur devrait avoir le véhicule remorqué à leurs propres frais.</p>
                                            <p>Condition: Untested - Sold As-Is</p>
                                            <p>Les employés de UpDeal, de ses sous-traitants et de sociétés affiliées, des employés du gouvernement de New York et de ceux qui offrent au nom de la propriétérocité, de ses sous-traitants et de sociétés affiliées et d'employés du gouvernement de New York.
                                                ne sont pas autorisés à offrir ou à acheter des actifs de NYC Fleet / Dcas. </p>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Condition</h5>
                                            <p>Cet actif est répertorié pour le compte d'une agence de chargement de la loi ou d'un autre partenaire ("Vendeur") de biens domestiques.com sur un vendu tel quel, où est, avec toutes les défauts, sans représentation ni garantie de la propriétéroom.com
                                                ou vendeur. Dans de nombreux cas, la voiture, le bateau, le camion, la moto, les aéronefs, les tondeuses / tracteurs, etc. ("Asset") vendu sur la propriétéroom.com provient de la saisie ou de la confiscation, et le vendeur ne possède généralement pas de connaissances à base d'usage
                                                de l'actif. De plus, la propriétéroom.com n'inspecte pas physiquement l'actif et ne peut pas attester de conditions de travail réelles. La propriétéroque.com et le vendeur rassemblent des informations sur l'actif des sources autoritaires;
                                                Néanmoins, les erreurs peuvent apparaître de temps en temps dans la liste. Propriétéroque.com met en garde tout utilisateur, acheteur, soumissionnaire, etc. ("acheteur") pour tenter de confirmer, avec nous, des informations d'information à une décision d'enchères / achats.</p>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Enchère</h5>
                                            <p>À ce stade, UPEDEL accepte uniquement les soumissionnaires des États-Unis, du Canada et du Mexique sur des véhicules et des équipements industriels lourds.Le bouton enchère maintenant apparaîtra sur les enchères où vous êtes qualifié pour passer une offre.</p>
                                        </div>
                                        <div className="item">
                                            <h5 className="subtitle">Responsabilité de l'acheteur</h5>
                                            <p>L'acheteur recevra une notification par courrier électronique de la propriétéroom.com suivant la clôture d'une vente aux enchères.Après la vérification de la fraude et le règlement de paiement, nous courrons les instructions de l'acheteur pour récupérer l'actif de la
                                                Lieu d'appel volontaire répertorié ci-dessus.</p>
                                            <p>Tous les frais d'expédition, de logistique, de transport, de douane, de frais, d'impôts, d'exportation / d'importation et de tous les coûts associés sont la seule responsabilité de l'acheteur.Aucune aide d'expédition, de douane, d'exportation ou d'importation est
                                                Disponible de UPEDEL.</p>
                                            <p>Le cas échéant d'un actif donné, l'acheteur est responsable de la détermination des exigences d'enregistrement des véhicules automobiles dans la compétence applicable ainsi que des coûts, y compris des frais, des frais d'inscription, des taxes, etc.,
                                                dû à la suite de l'acheteur enregistrant un actif;Par exemple, l'acheteur porte la seule responsabilité de tous les titres / enregistrements / smog et d'autres frais de ce type.</p>
                                            <p>L'acheteur est responsable de tous les frais de stockage au moment de la prise en charge.Voir ci-dessus dans des moments de prise en charge importants pour des exigences spécifiques pour cet actif, mais généralement les actifs doivent être récupérés dans les 2 jours ouvrables de paiement autrement.
                                                Des frais de stockage supplémentaires seront appliqués.</p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <div className="tab-pane fade show" id="delevery">
                                <div className="shipping-wrapper">
                                    <div className="item">
                                        <h5 className="title">expédition</h5>
                                        <div className="table-wrapper">
                                            <table className="shipping-table">
                                                <thead>
                                                    <tr>
                                                        <th>Méthodes de livraison disponibles </th>
                                                        <th>Prix</th>
                                                    </tr>
                                                </thead>
                                                <tbody>
                                                    <tr>
                                                        <td>Pick-up client (dans les 10 jours)</td>
                                                        <td>$0.00</td>
                                                    </tr>
                                                    <tr>
                                                        <td>Expédition standard (5-7 jours ouvrables)</td>
                                                        <td>N'est pas applicable</td>
                                                    </tr>
                                                    <tr>
                                                        <td>Expedited Shipping (2-4 business days)</td>
                                                        <td>N'est pas applicable</td>
                                                    </tr>
                                                </tbody>
                                            </table>
                                        </div>
                                    </div>
                                    <div className="item">
                                        <h5 className="title">Notes</h5>
                                        <p>S'il vous plaît examiner attentivement notre politique d'expédition et de retour avant de vous engager à une offre.De temps en temps, et à sa seule discrétion, UPDEL peut changer la structure des frais en vigueur pour l'expédition et la manutention.</p>
                                    </div>
                                </div>
                            </div>
                            <div className="tab-pane fade show" id="questions">
                                <h5 className="faq-head-title">Questions fréquemment posées</h5>
                                <div className="faq-wrapper">
                                    <div className="faq-item">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">How to start bidding?</span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                    <div className="faq-item">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">Security Deposit / Bidding Power </span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                    <div className="faq-item">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">Delivery time to the destination port </span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                    <div className="faq-item">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">How to register to bid in an auction?</span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                    <div className="faq-item open active">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">How will I know if my bid was successful?</span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                    <div className="faq-item">
                                        <div className="faq-title">
                                            <img src="http://188.225.18.145/assets/css/img/faq.png" alt="css"/><span className="title">What happens if I bid on the wrong lot?</span><span className="right-icon"></span>
                                        </div>
                                        <div className="faq-content">
                                            <p>All successful bidders can confirm their winning bid by checking the “UpDeal”. In addition, all successful bidders will receive an email notifying them of their winning bid after the auction closes.</p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </section>
                {/* <!--============= Product Details Section Ends Here =============--> */}
            </>
        )
    } else {
        return (
            <>
                <div>loading</div>
            </>
        )
    }
}

export default BidDetail;

